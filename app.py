from flask import Flask, request, render_template_string

app = Flask(__name__)

# Modern El Clasico Theme CSS
base_style = """
<style>
    body {
        background: radial-gradient(circle, #1a1a1a 0%, #000000 100%);
        color: white;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        height: 100vh;
        margin: 0;
        text-align: center;
    }
    .container {
        border: 2px solid #c5a059;
        padding: 50px;
        border-radius: 15px;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        box-shadow: 0 0 20px rgba(197, 160, 89, 0.2);
    }
    h1 { color: #c5a059; text-transform: uppercase; letter-spacing: 5px; margin-bottom: 10px; }
    p { margin-bottom: 25px; opacity: 0.8; }
    .btn {
        background: #c5a059;
        border: none;
        padding: 15px 30px;
        color: black;
        font-weight: bold;
        cursor: pointer;
        border-radius: 5px;
        transition: 0.3s;
    }
    .btn:hover { background: #fff; transform: scale(1.05); }
    input[type="text"], input[type="password"] {
        padding: 12px;
        margin: 10px;
        border-radius: 5px;
        border: 1px solid #c5a059;
        background: #111;
        color: white;
        outline: none;
    }
</style>
"""

@app.route('/')
def index():
    template = f"""
    {base_style}
    <div class="container">
        <h1>El Clásico</h1>
        <p>The Ultimate Battle: Real Madrid vs FC Barcelona</p>
        <p>Who do you think will win?</p>
        <div id="action-area">
            <button class="btn" onclick="showInput()">Click ME!</button>
        </div>
    </div>

    <script>
        function showInput() {{
            document.getElementById('action-area').innerHTML = `
                <input type="text" id="predBox" placeholder="Enter your prediction...">
                <button class="btn" onclick="handleRefresh()">Submit</button>
            `;
        }}
        function handleRefresh() {{
            // Reloads the current page
            window.location.reload();
        }}
    </script>
    """
    return render_template_string(template)

@app.route('/login', methods=['GET', 'POST'])
def login():
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    
    if request.method == 'POST':
        # Vulnerable to SSTI: user and password inputs are rendered back
        # Use {{ 7*7 }} to test
        response_template = f"""
        {base_style}
        <div class="container">
            <h1>Access Denied</h1>
            <p>{username}</p>
            <br>
            <a href="/login" style="color: #c5a059; text-decoration: none; font-weight: bold;">Try Again</a>
        </div>
        """
        return render_template_string(response_template)

    return f"""
    {base_style}
    <div class="container">
        <h1>Official Scout Login</h1>
        <p>Enter credentials to access match data</p>
        <form method="POST">
            <input type="text" name="username" placeholder="Username" required autocomplete="off"><br>
            <input type="password" name="password" placeholder="Password" required autocomplete="off"><br>
            <button type="submit" class="btn">Login</button>
        </form>
    </div>
    """

if __name__ == '__main__':
    app.run(debug=True, port=5001)