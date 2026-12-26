from pathlib import Path
from unittest import TestCase
from unittest.mock import Mock

from flask import Flask, render_template


class AddonListTests(TestCase):
	def test_caption_counts_matching_rows(self):
		templates = Path(__file__).resolve().parents[1] / "src/frontend/templates"
		app = Flask(__name__, template_folder=str(templates))
		app.add_url_rule("/", endpoint="frontend.index")
		query = Mock()
		query.forAddon.return_value.asdict.return_value = {}
		with app.test_request_context():
			for count, caption in ((0, "0 results"), (1, "1 result"), (2, "2 results")):
				with self.subTest(count=count):
					query.matchingAddons = [{"addonId": str(i)} for i in range(count)]
					html = render_template("partials/addonList.html", query=query)
					self.assertIn(f"<caption>{caption}</caption>", html)
					self.assertEqual(html.count('scope="row"'), count)
