import pathlib, unittest
from slop_check import scan

def keys(src, name="a.tsx"):
    return {f[1] for f in scan(pathlib.Path(name), src)}

class T(unittest.TestCase):
    def test_multiline_img(self):
        self.assertIn("img-alt", keys('<img\n  src="x.png" />'))
    def test_img_with_arrow_and_alt(self):
        self.assertNotIn("img-alt", keys('<img onLoad={() => go()} alt="Chart" />'))
    def test_code_identifier_not_copy(self):
        self.assertNotIn("copy", keys("const unlock = () => mutex.unlock()"))
    def test_visible_copy(self):
        self.assertIn("copy", keys("<h1>Unlock your potential</h1>"))
        self.assertIn("copy", keys("<p>\n  Supercharge the team\n</p>"))
    def test_anchor_not_color(self):
        self.assertNotIn("hex", keys('<a href="#facade">x</a>'))
    def test_color(self):
        self.assertIn("hex", keys('<p style={{color: "#ff0000"}}>x</p>'))
    def test_focus_replaced(self):
        self.assertNotIn("focus", keys('<input className="outline-none focus-visible:ring-2" />'))
    def test_div_click_multiline(self):
        self.assertIn("div-click", keys('<div\n onClick={() => a()}\n>x</div>'))
    def test_accept(self):
        self.assertNotIn("gradient", keys('<i className="from-purple-500" /> {/* slop-ok brand */}'))

    def test_new_tells(self):
        found = keys('<p className="uppercase tracking-widest border-l-4 mt-[13px] animate-ping">\U0001F680 Go</p>')
        self.assertTrue({"eyebrow", "side-bar", "off-grid", "pulse", "emoji"} <= found)
    def test_on_grid_ok(self):
        self.assertNotIn("off-grid", keys('<p className="mt-[16px] p-4">x</p>'))

if __name__ == "__main__":
    unittest.main()
