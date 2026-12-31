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
    def test_content_phrases(self):
        self.assertIn("copy", keys("<p>Look no further for hassle-free tools</p>"))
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

    def test_token_definition_ok(self):
        self.assertNotIn("hex", keys(":root{--a:#fff;--b:#000000}", "a.html"))

    def test_native_controls(self):
        self.assertIn("native-control", keys("<select><option>a</option></select>"))
        self.assertNotIn("native-control", keys("<input type=\"file\" />", "components/ui/dropzone.tsx"))
    def test_password(self):
        self.assertIn("password-toggle", keys('<Input type="password" />'))
        self.assertNotIn("password-toggle", keys('<Input type={show ? "text" : "password"} />'))
    def test_browser_dialog(self):
        self.assertIn("browser-dialog", keys("if (confirm('Delete?')) go()"))
        self.assertNotIn("browser-dialog", keys("await dialog.confirm('x')"))

if __name__ == "__main__":
    unittest.main()
