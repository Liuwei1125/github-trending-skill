import importlib.util
import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "fetch_trending.py"


def load_module():
    spec = importlib.util.spec_from_file_location("fetch_trending", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SAMPLE_HTML = """
<html>
  <body>
    <article class="Box-row">
      <a href="/sponsors/mattpocock">Sponsor</a>
      <h2 class="h3 lh-condensed">
        <a href="/openai/codex">
          <span>openai</span>
          /
          <span>codex</span>
        </a>
      </h2>
      <p class="col-9 color-fg-muted my-1 pr-4">
        Lightweight coding agent for terminal workflows.
      </p>
      <span itemprop="programmingLanguage">Python</span>
      <a class="Link--muted d-inline-block mr-3" href="/openai/codex/stargazers">
        12,345
      </a>
      <a class="Link--muted d-inline-block mr-3" href="/openai/codex/forks">
        678
      </a>
      <span class="d-inline-block float-sm-right">
        321 stars today
      </span>
      <a href="/apps/dependabot">dependabot</a>
    </article>
  </body>
</html>
"""


class FetchTrendingTests(unittest.TestCase):
    def test_build_url_defaults_to_daily_all_languages(self):
        module = load_module()

        self.assertEqual(
            module.build_url(language=None, since="daily", spoken_language=None),
            "https://github.com/trending?since=daily",
        )

    def test_build_url_encodes_language_and_spoken_language(self):
        module = load_module()

        self.assertEqual(
            module.build_url(language="c++", since="weekly", spoken_language="zh"),
            "https://github.com/trending/c%2B%2B?since=weekly&spoken_language_code=zh",
        )

    def test_parse_trending_html_extracts_overview_fields(self):
        module = load_module()

        repos = module.parse_trending_html(SAMPLE_HTML, limit=5)

        self.assertEqual(
            repos,
            [
                {
                    "rank": 1,
                    "repo": "openai/codex",
                    "url": "https://github.com/openai/codex",
                    "description": "Lightweight coding agent for terminal workflows.",
                    "language": "Python",
                    "total_stars": 12345,
                    "forks": 678,
                    "current_period_stars": 321,
                    "author": "openai",
                    "name": "codex",
                    "author_avatar": "https://github.com/openai.png",
                    "primary_lang": "Python",
                    "lang_color": "#3572A5",
                    "full_name": "openai/codex",
                    "title": "Lightweight coding agent for terminal workflows.",
                    "title_en": "Lightweight coding agent for terminal workflows.",
                    "summary": "Lightweight coding agent for terminal workflows.",
                    "summary_en": "Lightweight coding agent for terminal workflows.",
                }
            ],
        )

    def test_cli_outputs_report_metadata_and_repositories(self):
        module = load_module()

        with mock.patch.object(module, "fetch_html", return_value=SAMPLE_HTML):
            stdout = io.StringIO()
            with redirect_stdout(stdout):
                module.main(["--language", "python", "--since", "daily", "--date", "2026-04-28"])

        output = json.loads(stdout.getvalue())
        self.assertEqual(output["date"], "2026-04-28")
        self.assertEqual(output["since"], "daily")
        self.assertEqual(output["language"], "python")
        self.assertIsNone(output["spoken_language"])
        self.assertEqual(output["url"], "https://github.com/trending/python?since=daily")
        self.assertEqual(output["repositories"][0]["repo"], "openai/codex")
        self.assertEqual(output["repositories"][0]["full_name"], "openai/codex")
        self.assertEqual(output["repositories"][0]["author"], "openai")
        self.assertEqual(output["repositories"][0]["name"], "codex")
        self.assertEqual(output["repositories"][0]["primary_lang"], "Python")
        self.assertEqual(output["repositories"][0]["lang_color"], "#3572A5")
        self.assertEqual(output["repositories"][0]["updated_at"], "2026-04-28T00:00:00Z")

    def test_cli_outputs_markdown_overview_when_requested(self):
        module = load_module()

        with mock.patch.object(module, "fetch_html", return_value=SAMPLE_HTML):
            stdout = io.StringIO()
            with redirect_stdout(stdout):
                module.main(
                    [
                        "--language",
                        "python",
                        "--since",
                        "daily",
                        "--date",
                        "2026-04-28",
                        "--format",
                        "markdown",
                    ]
                )

        output = stdout.getvalue()
        self.assertIn("# GitHub Trending Daily Report", output)
        self.assertIn("| # | Repo | Total Stars | Today | Lang | Description |", output)
        self.assertIn("| 1 | openai/codex | 12,345 | +321 | Python | Lightweight coding agent", output)


if __name__ == "__main__":
    unittest.main()
