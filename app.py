import os
from flask import Flask

app = Flask(__name__)

# Route for the Home page
@app.route('/')
def home():
    return """
    <!doctype html>
<html>
    <head>
        <link rel="stylesheet" href="style.css">
        <title>Ezy</title>
        <style>
            /* Layout styling */
            .navbar {
                display: flex;
                justify-content: space-between;
                align-items: center;
                background-color: orange;
                padding: 10px 20px;
            }
            h1 {
               margin: 0;
               font-weight: lighter;
               font-size: 50px;
               color: white;
               font-family:'Gill Sans', 'Gill Sans MT', Calibri, 'Trebuchet MS', sans-serif;
            }
            img {
                width: 50px;
                cursor: pointer;
            }

            /* Hidden Menu Styling */
            .popout-menu {
                display: none; /* Starts completely hidden */
                background-color: #333;
                padding: 20px;
                position: absolute;
                right: 20px;
                top: 80px;
                border-radius: 8px;
                width: 200px;
                z-index: 100;
            }
            .popout-menu a {
                color: white;
                display: block;
                padding: 10px 0;
                text-decoration: none;
                font-family: sans-serif;
            }
            .popout-menu a:hover {
                color: blue;
            }
            
            /* Style your buttons normally */
            button {
                background-color: orange;
                padding: 10px;
                border-radius: 10px;
                font-weight: bold;
                font-family: Arial, Helvetica, sans-serif;
                color: white;
                border: none; 
                cursor: pointer;
                margin-top: 10px;
                margin-right: 5px;
            }

            /* Paragraph styling for the About text */
            .par {
                font-family: Arial, Helvetica, sans-serif;
                padding: 20px;
                font-size: 18px;
                line-height: 1.5;
            }

            /* This class ONLY handles making things disappear */
            .hidden {
                display: none !important;
            }
        </style>
    </head>
    <body>
        <div class="navbar">
            <h1>EzyGames</h1>
            <img onclick="boom()" id="more" src="https://www.svgrepo.com/show/26445/menu-symbol-of-three-parallel-lines.svg">
        </div>
         <p class="hidden par" id="mypar">Welcome to EzyGames! This website has been built by the developer 'boomboocat' and Google Gemini as help.</p>

        <div id="myMenu" class="popout-menu">
            <a href="#home" id="home" onclick="goHome()">Home</a>
            <a href="#games" id="games" onclick="token()">All Games</a>
            <a href="#about" id="about" onclick="about()">About Us</a>
        </div>
        
        <a href="https://webtokens-46464193-d16b4.web.app/">
            <button class="newbutton hidden" id="tokenBtn">WebTokens</button>
        </a>
        
        <a href="https://bclicker-61979151-a9b23.web.app/">
            <button class="first hidden" id="matrixBtn">Matrix Clicker</button>
        </a>

        <script>
           // Toggles the dropdown menu open and closed
           function boom() {
              var menu = document.getElementById('myMenu');
              if (menu.style.display === "block") {
                  menu.style.display = "none";
              } else {
                  menu.style.display = "block";
              }
           }
           
           // Shows the game buttons and HIDES the About text
           function token() {
              var btn = document.getElementById('tokenBtn');
              var btn2 = document.getElementById('matrixBtn');
              var p = document.getElementById('mypar');
              
              btn.classList.remove('hidden');
              btn2.classList.remove('hidden');
              p.classList.add('hidden'); // Hide about section if switching tabs
           }

           // Hides the game buttons and HIDES the About text when "Home" is clicked
           function goHome() {
              var btn = document.getElementById('tokenBtn');
              var btn2 = document.getElementById('matrixBtn');
              var p = document.getElementById('mypar');
              
              btn.classList.add('hidden');
              btn2.classList.add('hidden');
              p.classList.add('hidden'); // Reset about text back to hidden

              document.getElementById('myMenu').style.display = "none"; 
           }

           // 2. New function: Shows About text and HIDES game buttons
           function about() {
              var btn = document.getElementById('tokenBtn');
              var btn2 = document.getElementById('matrixBtn');
              var p = document.getElementById('mypar');

              p.classList.remove('hidden'); // Show the paragraph!
              btn.classList.add('hidden');    // Hide games
              btn2.classList.add('hidden');   // Hide games

              document.getElementById('myMenu').style.display = "none"; 
           }
        </script>
    </body>
</html>
    """

if __name__ == '__main__':
    # Checks if the server is running on Render. If not, it turns on debug mode.
    is_production = os.environ.get('RENDER')
    
    if is_production:
        app.run(debug=False)
    else:
        app.run(debug=True)
