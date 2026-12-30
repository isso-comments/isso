# -*- encoding: utf-8 -*-

import unittest

from isso import utils
from isso.utils import parse


class TestUtils(unittest.TestCase):
    def test_anonymize(self):
        examples = [
            ("12.34.56.78", "12.34.56.0"),
            ("1234:5678:90ab:cdef:fedc:ba09:8765:4321", "1234:5678:90ab:0000:0000:0000:0000:0000"),
            ("::ffff:127.0.0.1", "127.0.0.0"),
        ]

        for addr, anonymized in examples:
            self.assertEqual(utils.anonymize(addr), anonymized)

    def test_str(self):
        # Accept a str on both Python 2 and Python 3, for
        # convenience.
        examples = [
            ("12.34.56.78", "12.34.56.0"),
            ("1234:5678:90ab:cdef:fedc:ba09:8765:4321", "1234:5678:90ab:0000:0000:0000:0000:0000"),
            ("::ffff:127.0.0.1", "127.0.0.0"),
        ]

        for addr, anonymized in examples:
            self.assertEqual(utils.anonymize(addr), anonymized)

    def test_thread_url(self):
        origin = "https://blog.example"
        self.assertEqual(utils.thread_url(origin, "/2024/post/"), "https://blog.example/2024/post/")
        self.assertEqual(utils.thread_url(origin, "2024/post/"), "https://blog.example/2024/post/")
        self.assertEqual(
            utils.thread_url(origin, "https://blog.example/2024/post/"),
            "https://blog.example/2024/post/",
        )
        self.assertEqual(utils.thread_url(origin, "//cdn.example/post/"), "https://cdn.example/post/")
        self.assertEqual(utils.thread_url(origin + "/", "/post/"), "https://blog.example/post/")


class TestParse(unittest.TestCase):
    def test_thread(self):
        self.assertEqual(parse.thread("asdf"), (None, "Untitled."))

        self.assertEqual(
            parse.thread("""
            <html>
            <head>
                <title>Foo!</title>
            </head>
            <body>
                <header>
                    <h1>generic website title.</h1>
                    <h2>subtile title.</h2>
                </header>
                <article>
                    <header>
                        <h1>Can you find me?</h1>
                    </header>
                    <div id="isso-thread">
                    </div>
                </article>
            </body>
            </html>"""),
            (None, "Can you find me?"),
        )

        self.assertEqual(
            parse.thread("""
            <html>
            <body>
            <h1>I'm the real title!1
            <div data-title="No way%21" id="isso-thread">
            """),
            (None, "No way!"),
        )

        self.assertEqual(
            parse.thread("""
            <div id="isso-thread" data-title="Test" data-isso-id="test">
            """),
            ("test", "Test"),
        )

        self.assertEqual(parse.thread('<div id="isso-thread" data-isso-id="Fuu.">'), ("Fuu.", "Untitled."))
