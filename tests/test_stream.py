import json
import unittest

from stream_parser import accumulate, content_of, from_text, parse_sse


def event(text):
    return json.dumps({"choices": [{"delta": {"content": text}}]})


class StreamTests(unittest.TestCase):
    def test_parse_sse_stops_at_done(self):
        lines = [f"data: {event('Hi')}", "", f"data: {event(' there')}", "data: [DONE]", f"data: {event('NO')}"]
        events = parse_sse(lines)
        self.assertEqual(len(events), 2)
        self.assertEqual(accumulate(events), "Hi there")

    def test_ignores_comments_and_non_data(self):
        self.assertEqual(parse_sse([": keepalive", "event: message", f"data: {event('x')}"]), [{"choices": [{"delta": {"content": "x"}}]}])

    def test_from_text(self):
        text = "\n".join([f"data: {event('a')}", f"data: {event('b')}", "data: [DONE]"])
        self.assertEqual(from_text(text), "ab")

    def test_content_of_malformed_event(self):
        self.assertEqual(content_of({}), "")
        self.assertEqual(content_of({"choices": []}), "")


if __name__ == "__main__":
    unittest.main()
