import os
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 8000))

# Function to check username
def check_username(username):
    if len(username) == 6 and not username.isdigit() and not username[0].isdigit():
        return True
    return False

# Function to check password
def check_password(password):
    if "SWUSTCST" in password:
        return True
    return False

# Function to check Pythagorean Theorem
def is_pythagorean(a, b, c):
    if a >= 1 and b >= 1 and c >= 1 and a * a + b * b == c * c:
        return True
    return False

# The HTML page (login page and Pythagorean checker)
HTML_PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SWUST Login</title>
  <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
</head>
<body class="bg-gray-100 flex items-center justify-center min-h-screen">

  <div id="mainBox" class="w-full max-w-md bg-white shadow-lg rounded-2xl p-8 border border-gray-200">
      <p class="text-center mt-4 font-small">&copy MD RABIUL AWAL SHUVO</p>
    <h2 class="text-2xl font-bold text-center text-gray-800">Login</h2>
    <p class="text-sm text-center text-gray-500 mb-4">Enter your username and password</p>

    <input type="text" id="username" placeholder="Username"
      class="w-full border border-gray-300 rounded-lg px-4 py-3 mb-3 outline-none focus:ring-2 focus:ring-green-400">

    <input type="password" id="password" placeholder="Password"
      class="w-full border border-gray-300 rounded-lg px-4 py-3 mb-3 outline-none focus:ring-2 focus:ring-green-400">

    <button onclick="login()"
      class="w-full bg-green-500 text-white font-semibold py-3 rounded-lg hover:bg-green-600 transition cursor-pointer">
      Login
    </button>

    <p id="msg" class="text-center mt-4 font-medium"></p>
  </div>

  <script>
    async function login() {
      let username = document.getElementById("username").value;
      let password = document.getElementById("password").value;

      let response = await fetch("/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username: username, password: password })
      });

      let result = await response.json();
      let msg = document.getElementById("msg");
      msg.innerText = result.message;

      if (result.success) {
        document.getElementById("mainBox").innerHTML = `
          <h2 class="text-3xl font-bold text-center text-green-600 mb-4">Login Successful</h2>
          <p class="text-center text-gray-700 mb-4">
            Username: <span class="text-red-500 font-semibold">${username}</span>
          </p>
          <p class="text-center text-gray-700 mb-4">
            Password: <span id="passwordText" class="text-red-500 font-semibold">********</span>
            <button id="toggleBtn" onclick="togglePassword()" class="ml-2 px-2 py-1 bg-slate-200 rounded">
              Show
            </button>
          </p>

          <h3 class="text-xl font-semibold text-center text-gray-800 mb-4">Pythagorean Checker</h3>

          <input type="number" id="a" placeholder="Enter a"
            class="w-full border border-gray-300 rounded-lg px-4 py-3 mb-3 outline-none focus:ring-2 focus:ring-green-400">

          <input type="number" id="b" placeholder="Enter b"
            class="w-full border border-gray-300 rounded-lg px-4 py-3 mb-3 outline-none focus:ring-2 focus:ring-green-400">

          <input type="number" id="c" placeholder="Enter c"
            class="w-full border border-gray-300 rounded-lg px-4 py-3 mb-3 outline-none focus:ring-2 focus:ring-green-400">

          <button onclick="checkPythagorean()"
            class="w-full bg-green-500 text-white font-semibold py-3 rounded-lg hover:bg-green-600 transition cursor-pointer">
            Check Numbers
          </button>

          <button onclick="goBack()"
            class="w-full mt-3 bg-red-500 text-white font-semibold py-3 rounded-lg hover:bg-red-600 transition cursor-pointer">
            Logout
          </button>

          <p id="result" class="text-center mt-4 font-medium"></p>
        `;
      }
    }

    async function checkPythagorean() {
      let a = document.getElementById("a").value;
      let b = document.getElementById("b").value;
      let c = document.getElementById("c").value;

      // Check if any value is less than 1, and alert the user
      if (a < 1 || b < 1 || c < 1) {
        alert("Numbers must be greater than or equal to 1.");
        return;
      }

      let response = await fetch("/pythagorean", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ a: a, b: b, c: c })
      });

      let result = await response.json();
      let output = document.getElementById("result");
      output.innerText = result.message;
    }

    function goBack() {
      location.reload();
    }

    let hidden = true;

    function togglePassword() {
      let text = document.getElementById("passwordText");
      let btn = document.getElementById("toggleBtn");

      if (hidden) {
        text.innerText = "SWUSTCST"; // Show password as it was
        btn.innerText = "Hide";
        hidden = false;
      } else {
        text.innerText = "********"; // Hide password
        btn.innerText = "Show";
        hidden = true;
      }
    }
  </script>

</body>
</html>
"""

# Request handler class
class MyHandler(BaseHTTPRequestHandler):

    # Send HTML response
    def send_html(self, html):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode())

    # Send JSON response
    def send_json(self, data):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    # Handle GET request
    def do_GET(self):
        if self.path == "/":
            self.send_html(HTML_PAGE)
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"404 Not Found")

    # Handle POST request
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode()
        data = json.loads(body)

        # Login route
        if self.path == "/login":
            username = data.get("username", "")
            password = data.get("password", "")

            if not check_username(username):
                self.send_json({
                    "success": False,
                    "message": "Username must be 6 characters, not start with a number or be all numbers."
                })
                return

            if not check_password(password):
                self.send_json({
                    "success": False,
                    "message": "Password must contain 'SWUSTCST'."
                })
                return

            self.send_json({
                "success": True,
                "message": "Login successful."
            })

        # Pythagorean route
        elif self.path == "/pythagorean":
            try:
                a = int(data.get("a", 0))
                b = int(data.get("b", 0))
                c = int(data.get("c", 0))

                if is_pythagorean(a, b, c):
                    self.send_json({
                        "success": True,
                        "message": "These numbers are Pythagorean."
                    })
                else:
                    self.send_json({
                        "success": False,
                        "message": "These numbers are not Pythagorean."
                    })
            except ValueError:
                self.send_json({
                    "success": False,
                    "message": "Please enter valid numbers for a, b, and c."
                })

        else:
            self.send_json({
                "success": False,
                "message": "Invalid route."
            })


# Start the server
server = HTTPServer((HOST, PORT), MyHandler)
print(f"Server running at http://{HOST}:{PORT}")
server.serve_forever()