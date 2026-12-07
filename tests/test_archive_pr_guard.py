"""Regression tests for stale/duplicate publication PR protection."""
import importlib.util
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("archive_pr_guard", ROOT / "tools" / "archive_pr_guard.py")
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)
release_spec = importlib.util.spec_from_file_location("archive_release", ROOT / "tools" / "release.py")
release = importlib.util.module_from_spec(release_spec)
release_spec.loader.exec_module(release)
archive_spec = importlib.util.spec_from_file_location("archive_pdf", ROOT / "tools" / "archive_pdf.py")
archiver = importlib.util.module_from_spec(archive_spec)
archive_spec.loader.exec_module(archiver)


class ArchiveGuardTests(unittest.TestCase):
    def test_edition_accepts_lf_and_crlf_front_matter(self):
        for ending in ("\n", "\r\n"):
            with self.subTest(ending=repr(ending)):
                self.assertEqual(guard.edition(
                    f'---{ending}edition: "1.2.1"{ending}title: Test{ending}---{ending}'
                ), "1.2.1")

    def test_identical_archive_does_not_open_another_pr(self):
        self.assertEqual(guard.classify("1.2.1", "1.2.1", b"pdf", b"pdf"), 10)

    def test_same_edition_different_bytes_is_an_error(self):
        self.assertEqual(guard.classify("1.2.1", "1.2.1", b"first", b"second"), 20)
        self.assertEqual(guard.classify("1.2.1", "1.2.2", b"first", b"second"), 20)

    def test_superseded_archive_is_an_error(self):
        self.assertEqual(guard.classify("1.2.1", "1.2.2", None, b"pdf"), 21)

    def test_new_unarchived_edition_can_proceed(self):
        self.assertEqual(guard.classify("1.2.3", "1.2.2", None, b"pdf"), 0)
        self.assertEqual(guard.classify("1.2.2", "1.2.2", None, b"pdf"), 0)

    def test_archive_only_requires_release_only_body_and_paths(self):
        base = ('---\nedition: "1.2.3"\ndate: "1 ianuarie 2025"\n---\n'
                '# Cartea\n\nText editorial.\n')
        released = ('---\nedition: "1.2.4"\ndate: "22 octombrie 2026"\n---\n'
                    '# Cartea\n\nText editorial.\n')
        allowed = [f"{guard.STEM}.md", "docs/.publication.json",
                   f"docs/{guard.STEM}_1.2.4.pdf", "content/book/manifest.json",
                   "content/book/fragments/BOOK-0001.md"]
        self.assertTrue(guard.is_archive_only(allowed, base, released))
        editorial = released.replace("Text editorial.", "Text editorial nou.")
        self.assertFalse(guard.is_archive_only(allowed + ["wiki/colectii/new.md"], base, editorial))
        self.assertFalse(guard.is_archive_only(allowed, base, editorial))
        self.assertFalse(guard.is_archive_only(["docs/.publication.json"], base, base))
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp); docs = root / "docs"; docs.mkdir()
            pdf = b"A" * 52_000
            (docs / f"{guard.STEM}_1.2.4.pdf").write_bytes(pdf)
            (docs / f"{guard.STEM}.pdf").write_bytes(pdf)
            wiki_downloads = root / "wiki/downloads"
            wiki_downloads.mkdir(parents=True)
            (wiki_downloads / f"{guard.STEM}.pdf").write_bytes(pdf)
            (docs / ".publication.json").write_text(json.dumps({
                "edition": "1.2.4", "archived_pdf": f"{guard.STEM}_1.2.4.pdf",
                "pdf_sha256": hashlib.sha256(pdf).hexdigest()}), encoding="utf-8")
            legacy_allowed = [f"{guard.STEM}.md", "docs/.publication.json",
                              f"docs/{guard.STEM}_1.2.4.pdf"]
            self.assertTrue(guard.is_archive_only(legacy_allowed, base, released, repo=root))
            (docs / ".publication.json").write_text("{}", encoding="utf-8")
            self.assertFalse(guard.is_archive_only(legacy_allowed, base, released, repo=root))

    def test_new_declared_edition_with_previous_pdf_mirror(self):
        """Reproduce the pre-build failure on the first bilingual release."""
        before = '---\nedition: "1.2.15"\n---\n# Book\n'
        after = before.replace("1.2.15", "1.3.0")
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            docs = root / "docs"
            docs.mkdir()
            pdf = b"%PDF" + b"x" * 52000
            (docs / f"{guard.STEM}_1.2.15.pdf").write_bytes(pdf)
            (docs / f"{guard.STEM}.pdf").write_bytes(pdf)
            metadata = docs / ".publication.json"
            metadata.write_text(json.dumps({
                "edition": "1.2.15", "archived_pdf": f"{guard.STEM}_1.2.15.pdf",
                "pdf_sha256": hashlib.sha256(pdf).hexdigest()}), encoding="utf-8")
            paths = [f"{guard.STEM}.md", "tools/bilingual_site.py"]
            for mode in ("previous", "missing", "invalid"):
                with self.subTest(metadata=mode):
                    if mode == "missing":
                        metadata.unlink()
                    elif mode == "invalid":
                        metadata.write_text("{invalid", encoding="utf-8")
                    report = guard._archive_only_report(paths, before, after, repo=root)
                    self.assertFalse(report["archive_only"])
                    self.assertFalse(report["checks"]["metadata_and_pdf_hash"]["passed"])
                    self.assertFalse(report["checks"]["pdf_copies"]["passed"])
                    self.assertTrue(report["pdf_copies"][f"docs/{guard.STEM}.pdf"]["exists"])
                    self.assertFalse(report["pdf_copies"][f"docs/{guard.STEM}.pdf"]["matches_archive"])
                    self.assertEqual((docs / f"{guard.STEM}.pdf").read_bytes(), pdf)

    def test_real_pr35_merge_classifies_archive_only_with_explanation(self):
        real_merge = "f7025a6f90aa47bdf203871086cddc3426835962"
        source_merge = "9810b2e408bba6937eb57f2254d2c51e9edfbaf7"
        with tempfile.TemporaryDirectory() as tmp:
            snapshot = pathlib.Path(tmp) / "pr35"
            subprocess.run(["git", "clone", "--shared", "--no-checkout",
                            str(ROOT), str(snapshot)], check=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            subprocess.run(["git", "checkout", "--detach", real_merge], cwd=snapshot,
                           check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            result = subprocess.run(
                [sys.executable, str(ROOT / "tools/archive_pr_guard.py"),
                 "--repo", str(snapshot), "--main-ref", source_merge,
                 "--classify-archive-only", "--explain"],
                check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            report = json.loads(result.stdout)
            self.assertTrue(report["archive_only"], report["rejection_reasons"])
            self.assertEqual(report["editions"], {"previous": "1.2.6", "current": "1.2.7"})
            self.assertEqual(report["topology"]["head"]["parents"],
                             [source_merge, "e70b68dbd36b1e92b84d9137b7d55c25422ed2f1"])
            self.assertEqual(report["release_reconstruction"]["validated_candidates"], 1)
            for check in ("manifest_fragments_manuscript", "metadata_and_pdf_hash",
                          "pdf_copies", "wiki_rendering"):
                self.assertTrue(report["checks"][check]["passed"], report["checks"][check])
            self.assertIn("wiki/introducere.md", report["changed_paths"])

    def test_real_pr35_rejects_independent_editorial_change(self):
        real_merge = "f7025a6f90aa47bdf203871086cddc3426835962"
        source_merge = "9810b2e408bba6937eb57f2254d2c51e9edfbaf7"
        with tempfile.TemporaryDirectory() as tmp:
            snapshot = pathlib.Path(tmp) / "pr35"
            subprocess.run(["git", "clone", "--shared", "--no-checkout",
                            str(ROOT), str(snapshot)], check=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            subprocess.run(["git", "checkout", "--detach", real_merge], cwd=snapshot,
                           check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            before = guard.git_show(snapshot, source_merge, guard.STEM + ".md").decode()
            after = (snapshot / (guard.STEM + ".md")).read_text(encoding="utf-8")
            changed = subprocess.check_output(
                ["git", "diff", "--name-only", source_merge, "HEAD"],
                cwd=snapshot, text=True).splitlines()
            edited = after.replace("Conventii.", "Conventii editoriale.", 1)
            self.assertFalse(guard.is_archive_only(
                changed, before, edited, repo=snapshot, source_ref=source_merge))
            intro_path = snapshot / "wiki/introducere.md"
            intro = intro_path.read_text(encoding="utf-8")
            intro_path.write_text(intro + "\nText editorial independent.\n", encoding="utf-8")
            self.assertFalse(guard.is_archive_only(
                changed + ["wiki/introducere.md"], before, after,
                repo=snapshot, source_ref=source_merge))

    def test_real_pr35_shallow_history_fails_closed(self):
        real_merge = "f7025a6f90aa47bdf203871086cddc3426835962"
        source_merge = "9810b2e408bba6937eb57f2254d2c51e9edfbaf7"
        with tempfile.TemporaryDirectory() as tmp:
            snapshot = pathlib.Path(tmp) / "pr35"
            shallow = pathlib.Path(tmp) / "shallow"
            subprocess.run(["git", "clone", "--shared", "--no-checkout",
                            str(ROOT), str(snapshot)], check=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            subprocess.run(["git", "checkout", "--detach", real_merge], cwd=snapshot,
                           check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            subprocess.run(["git", "init", str(shallow)], check=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            subprocess.run(["git", "-C", str(shallow), "fetch", "--depth=1",
                            str(snapshot), real_merge], check=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            subprocess.run(["git", "-C", str(shallow), "checkout", "--detach", "FETCH_HEAD"],
                           check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            before = guard.git_show(snapshot, source_merge, guard.STEM + ".md").decode()
            after = (snapshot / (guard.STEM + ".md")).read_text(encoding="utf-8")
            changed = subprocess.check_output(
                ["git", "diff", "--name-only", source_merge, real_merge],
                cwd=snapshot, text=True).splitlines()
            self.assertFalse(guard.is_archive_only(
                changed, before, after, repo=shallow, source_ref=source_merge))

    def test_archive_only_preserves_changelog_and_editorial_changes(self):
        before = ('---\nedition: "1.2.3"\n---\n# Cartea\nText editorial.\n'
                  '# Bibliografie si resurse de aprofundare\n')
        generated = ('## E.1. Modificari de la editia 1.2.3 la 1.2.4\n\n'
                     '- **Origine:** commitul `123456789abc`; mesaj: actualizare.\n'
                     '- Continutul monografiei: modificari ale sursei Markdown canonice.\n'
                     '- **Nota:** aceasta lista este generata din fisierele modificate;\n'
                     'detaliile editoriale se verifica in diff-ul commitului indicat.\n\n')
        valid = before.replace('edition: "1.2.3"', 'edition: "1.2.4"').replace(
            '# Bibliografie si resurse de aprofundare', generated +
            '# Bibliografie si resurse de aprofundare')
        # Adding a release changelog is a content change, even when its shape
        # matches release.py output. Archive-only commits preserve it as-is.
        self.assertNotEqual(guard._editorial_core(before), guard._editorial_core(valid))
        edited = valid.replace('actualizare.', 'actualizare si continut editorial nou.')
        self.assertNotEqual(guard._editorial_core(before), guard._editorial_core(edited))
        handwritten = valid.replace(generated, generated.replace(
            '- **Origine:**', '- **Origine editoriala:**'))
        self.assertNotEqual(guard._editorial_core(before), guard._editorial_core(handwritten))

        # A legitimate archive commit preserves the already generated
        # changelog while changing only publication metadata.
        archived = valid.replace('edition: "1.2.4"', 'edition: "1.2.5"')
        self.assertEqual(guard._editorial_core(valid), guard._editorial_core(archived))
        archive_paths = [f"{guard.STEM}.md", "docs/.publication.json",
                         f"docs/{guard.STEM}_1.2.5.pdf"]
        self.assertTrue(guard.is_archive_only(archive_paths, valid, archived))
        edited_archive = archived.replace('actualizare.', 'actualizare si text nou.')
        self.assertFalse(guard.is_archive_only(archive_paths, valid, edited_archive))
        handwritten_archive = archived.replace(
            'Origine:', 'Origine editoriala:')
        self.assertFalse(guard.is_archive_only(
            archive_paths, valid, handwritten_archive))

    def test_archive_only_removes_only_release_shaped_changelog(self):
        before = ('---\nedition: "1.2.3"\ndate: "1 ianuarie 2025"\n---\n'
                  '# Cartea\nText editorial.\n# Bibliografie si resurse de aprofundare\n')
        release_changelog = ('## E.1. Modificari de la editia 1.2.3 la 1.2.4\n\n'
                             '- **Origine:** commitul `123456789abc`; mesaj: actualizare.\n'
                             '- Continutul monografiei: modificari ale sursei Markdown canonice.\n'
                             '- **Nota:** aceasta lista este generata din fisierele modificate;\n'
                             'detaliile editoriale se verifica in diff-ul commitului indicat.\n\n')
        after = before.replace('edition: "1.2.3"', 'edition: "1.2.4"').replace(
            'date: "1 ianuarie 2025"', 'date: "22 octombrie 2026"').replace(
            '# Bibliografie si resurse de aprofundare',
            release_changelog + '# Bibliografie si resurse de aprofundare')
        paths = [f"{guard.STEM}.md", "docs/.publication.json",
                 f"docs/{guard.STEM}_1.2.4.pdf"]
        self.assertEqual(guard._editorial_core(before),
                         guard._editorial_core(before.replace(
                             'edition: "1.2.3"', 'edition: "1.2.4"').replace(
                             'date: "1 ianuarie 2025"', 'date: "22 octombrie 2026"')))
        self.assertNotEqual(guard._editorial_core(before),
                            guard._editorial_core(after))
        self.assertFalse(guard.is_archive_only(paths, before, after))

    def test_editorial_merge_archive_merge_and_verified_second_publication(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, check=True,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            git("init", "-b", "main")
            git("config", "user.email", "archive-e2e@example.invalid")
            git("config", "user.name", "Archive E2E")
            raw = (b'---\nedition: "1.2.5"\nprevious_edition: "1.2.4"\n'
                   b'changelog_anchor: "old"\ndate: "1 ianuarie 2025"\n'
                   b'author: "Autor"\nlicense: "CC"\ntitle: "Titlu"\n'
                   b'wiki: "https://example.test"\n---\n# Cartea\n'
                   b'*Editia 1.2.5 | 1 ianuarie 2025 | Autor: Autor | Licenta: CC*\n'
                   b'**Ce este nou fata de editia 1.2.4.** text\n'
                   b'- **Editia curenta:** 1.2.5, 1 ianuarie 2025 (editia precedenta: 1.2.4).\n'
                   b'- **Citare recomandata:** Autor (2025), *Titlu*, editia 1.2.5, 1 ianuarie 2025, https://example.test.\n'
                   b'*Sfarsitul editiei 1.2.5.*\n# Bibliografie si resurse de aprofundare\n')
            master_path = root / (guard.STEM + ".md")
            master_path.write_bytes(raw)
            fragments = root / "content/book/fragments"
            fragments.mkdir(parents=True)
            fragment = fragments / "BOOK-0001.md"
            fragment.write_bytes(raw)
            manifest_path = root / "content/book/manifest.json"
            manifest_path.write_text(json.dumps({
                "schema_version": 1, "source": guard.STEM + ".md",
                "last_generated_sha256": hashlib.sha256(raw).hexdigest(),
                "fragments": [{"id": "BOOK-0001", "path": "fragments/BOOK-0001.md"}]},
                indent=2) + "\n", encoding="utf-8")
            git("add", ".")
            git("commit", "-m", "canonical edition 1.2.4")
            git("switch", "-c", "editorial-change")

            editorial = raw.replace(b"**Ce este nou", b"Continut editorial nou.\n**Ce este nou")
            master_path.write_bytes(editorial)
            fragment.write_bytes(editorial)
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["last_generated_sha256"] = hashlib.sha256(editorial).hexdigest()
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
            git("add", ".")
            git("commit", "-m", "editorial content update")
            git("switch", "main")
            git("merge", "--no-ff", "editorial-change", "-m", "Merge editorial PR")
            source_merge = git("rev-parse", "HEAD").stdout.decode().strip()
            git("switch", "-c", "archive-pr")

            before = master_path.read_bytes().decode("utf-8")
            prior_edition = guard.edition(before)
            source_paths = git("diff", "--name-only", "HEAD^", "HEAD").stdout.decode().splitlines()
            source_sha = git("rev-parse", "HEAD").stdout.decode().strip()
            source_message = git("log", "-1", "--format=%B").stdout.decode()
            published = release.update_text(
                before, prior_edition, "1.2.6", "22 octombrie 2026",
                source_paths, source_message, source_sha).encode("utf-8")
            self.assertEqual(guard.edition(published.decode()), "1.2.6")
            master_path.write_bytes(published)
            fragment.write_bytes(published)
            manifest["last_generated_sha256"] = hashlib.sha256(published).hexdigest()
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

            (root / (guard.STEM + ".pdf")).write_bytes(b"A" * 52_000)
            archiver.archive(root)
            git("add", guard.STEM + ".md", "docs/README.md", "docs/.publication.json",
                "docs/" + guard.STEM + ".pdf", "docs/" + guard.STEM + "_1.2.6.pdf",
                "wiki/downloads/" + guard.STEM + ".pdf", "content/book/manifest.json",
                "content/book/fragments/BOOK-0001.md")
            git("commit", "-m", "archive edition 1.2.6")
            archive_commit = git("rev-parse", "HEAD").stdout.decode().strip()
            git("switch", "main")
            git("merge", "--no-ff", "archive-pr", "-m", "Merge archive PR")
            changed = git("diff", "--name-only", "HEAD^...HEAD").stdout.decode().splitlines()
            after = master_path.read_bytes().decode("utf-8")
            self.assertEqual(git("rev-parse", "HEAD^1").stdout.decode().strip(), source_merge)
            self.assertEqual(git("rev-parse", "HEAD^2").stdout.decode().strip(), archive_commit)
            self.assertTrue(guard.is_archive_only(changed, before, after, repo=root),
                            "changed=%r generated=%r" % (changed, guard._matches_generated_release(
                                root, before, after, changed)))
            classification = subprocess.run(
                [sys.executable, str(ROOT / "tools/archive_pr_guard.py"),
                 "--repo", str(root), "--main-ref", "HEAD^1",
                 "--classify-archive-only"], check=True, text=True,
                stdout=subprocess.PIPE).stdout.strip()
            self.assertEqual(classification, "true")
            shallow = pathlib.Path(tmp) / "shallow"
            git("clone", "--depth=2", "--no-local", str(root), str(shallow))
            shallow_before = guard.git_show(
                shallow, "HEAD^1", guard.STEM + ".md").decode("utf-8")
            shallow_after = (shallow / (guard.STEM + ".md")).read_text(encoding="utf-8")
            self.assertFalse(guard.is_archive_only(
                changed, shallow_before, shallow_after, repo=shallow),
                "a shallow checkout must not establish release provenance")
            shallow_classification = subprocess.run(
                [sys.executable, str(ROOT / "tools/archive_pr_guard.py"),
                 "--repo", str(shallow), "--main-ref", "HEAD^1",
                 "--classify-archive-only"], check=True, text=True,
                stdout=subprocess.PIPE).stdout.strip()
            self.assertEqual(shallow_classification, "false")
            archive_relative = "docs/" + guard.STEM + "_1.2.6.pdf"
            self.assertIn(archive_relative, changed)
            self.assertIn(archive_relative, git("ls-files").stdout.decode().splitlines())
            self.assertEqual(guard.edition(after), "1.2.6")

            # The archive merge triggers workflow_dispatch semantics, so no second edition tick.
            self.assertEqual(release.prepare(root, "workflow_dispatch"), "unchanged")
            self.assertEqual(guard.edition(master_path.read_text(encoding="utf-8")), "1.2.6")
            archived = root / "docs" / f"{guard.STEM}_1.2.6.pdf"
            immutable = archived.read_bytes()
            (root / (guard.STEM + ".pdf")).write_bytes(b"B" * 52_000)
            archiver.archive(root, reuse_existing=True)
            self.assertEqual(archived.read_bytes(), immutable)
            self.assertEqual((root / (guard.STEM + ".pdf")).read_bytes(), immutable)
            self.assertEqual((root / "docs" / (guard.STEM + ".pdf")).read_bytes(), immutable)
            archived.write_bytes(b"C" * 52_000)
            with self.assertRaisesRegex(ValueError, "Metadatele sau hash-ul arhivei istorice sunt invalide"):
                archiver.archive(root, reuse_existing=True)

    def test_open_pr_lookup_matches_exact_edition(self):
        rows = [
            {"number": 23, "title": "Archive edition 1.2.3 PDF and metadata"},
            {"number": 24, "title": "Archive edition 1.2.3 PDF and metadata"},
            {"number": 28, "title": "Archive edition 1.2.30 PDF and metadata"},
            {"number": 29, "title": "Unrelated workflow"},
        ]
        self.assertEqual(guard.open_archive_pr_numbers(rows, "1.2.3"), [23, 24])
        self.assertEqual(guard.open_archive_pr_numbers(rows, "1.2.4"), [])

    def test_open_pr_preflight_blocks_second_same_version(self):
        from unittest.mock import patch
        import subprocess
        import json
        fake = subprocess.CompletedProcess(
            args=["gh", "pr", "list"], returncode=0,
            stdout=json.dumps([
                {"number": 24, "title": "Archive edition 1.2.3 PDF and metadata"}
            ]), stderr=""
        )
        with patch.object(guard.subprocess, "run", return_value=fake) as run:
            self.assertEqual(guard.check_open_archive_prs(ROOT, "1.2.3"), 23)
            self.assertEqual(guard.check_open_archive_prs(ROOT, "1.2.4"), 0)
            self.assertEqual(run.call_args.args[0][:4],
                             ["gh", "pr", "list", "--base"])

    def test_open_pr_preflight_fails_closed_on_api_error(self):
        import subprocess
        from unittest.mock import patch
        failed = subprocess.CompletedProcess(
            args=["gh", "pr", "list"], returncode=1,
            stdout="", stderr="API error"
        )
        with patch.object(guard.subprocess, "run", return_value=failed):
            with self.assertRaisesRegex(RuntimeError, "API error"):
                guard.check_open_archive_prs(ROOT, "1.2.3")

    def test_real_git_snapshot_checks_archived_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, check=True,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            git("init")
            git("config", "user.email", "archive-test@example.invalid")
            git("config", "user.name", "Archive Test")
            (root / f"{guard.STEM}.md").write_bytes(
                f'---\r\nedition: "1.2.1"\r\n---\r\n'.encode("utf-8"))
            docs = root / "docs"
            docs.mkdir()
            archive = docs / f"{guard.STEM}_1.2.1.pdf"
            archive.write_bytes(b"A" * 52_000)
            git("add", ".")
            git("commit", "-m", "initial archive")
            self.assertEqual(guard.check(root, "HEAD"), 10)
            archive.write_bytes(b"B" * 52_000)
            self.assertEqual(guard.check(root, "HEAD"), 20)
            archive.unlink()
            (root / f"{guard.STEM}.md").write_text('edition: "1.2.2"\n', encoding="utf-8")
            newer = docs / f"{guard.STEM}_1.2.2.pdf"
            newer.write_bytes(b"C" * 52_000)
            self.assertEqual(guard.check(root, "HEAD"), 0)

    def test_real_git_snapshot_with_lf_front_matter(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, check=True,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            git("init")
            git("config", "user.email", "archive-test@example.invalid")
            git("config", "user.name", "Archive Test")
            (root / f"{guard.STEM}.md").write_bytes(
                b'---\nedition: "1.2.1"\n---\n')
            docs = root / "docs"
            docs.mkdir()
            (docs / f"{guard.STEM}_1.2.1.pdf").write_bytes(b"A" * 52_000)
            git("add", ".")
            git("commit", "-m", "initial archive")
            self.assertEqual(guard.check(root, "HEAD"), 10)


if __name__ == "__main__":
    unittest.main()
