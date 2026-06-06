from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route('/photo1.jpg')
def photo1():
    return send_from_directory('.', 'photo1.jpg')

@app.route('/photo2.jpg')
def photo2():
    return send_from_directory('.', 'photo2.jpg')

@app.route('/photo3.jpg')
def photo3():
    return send_from_directory('.', 'photo3.jpg')

@app.route('/photo4.jpeg')
def photo4():
    return send_from_directory('.', 'photo4.jpeg')

@app.route('/photo5.jpeg')
def photo5():
    return send_from_directory('.', 'photo5.jpeg')

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Bestie Day Surprise ❤️</title>

<style>
body{
    margin:0;
    font-family:Arial, sans-serif;
    background:linear-gradient(135deg,#ffb6c1,#ffdbe8);
    color:white;
    text-align:center;
}

.container{
    padding:40px 20px;
}

h1{
    font-size:55px;
}

#countdown{
    font-size:30px;
    font-weight:bold;
    margin-top:30px;
}

#surprise{
    display:block;
    max-width:1000px;
    margin:auto;
    background:rgba(255,255,255,0.2);
    backdrop-filter:blur(10px);
    padding:25px;
    border-radius:25px;
}

.gallery{
    display:flex;
    flex-wrap:wrap;
    justify-content:center;
    gap:15px;
    margin-top:20px;
}

.gallery img{
    width:250px;
    border-radius:20px;
    box-shadow:0 5px 15px rgba(0,0,0,0.2);
}
</style>

<script>

function updateCountdown() {

    const targetDate = new Date("June 8, 2026 00:00:00").getTime();
    const now = new Date().getTime();
    const diff = targetDate - now;

    if (diff <= 0) {

        document.getElementById("countdown").innerHTML =
        "🎉 Happy Bestie Day Princess! 🎉";

        document.getElementById("surprise").style.display = "block";

        return;
    }

    const days = Math.floor(diff / (1000 * 60 * 60 * 24));
    const hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
    const seconds = Math.floor((diff % (1000 * 60)) / 1000);

    document.getElementById("countdown").innerHTML =
    "💖 Bestie Day Countdown<br><br>" +
    days + " Days " +
    hours + " Hours " +
    minutes + " Minutes " +
    seconds + " Seconds";
}

setInterval(updateCountdown, 1000);
window.onload = updateCountdown;

</script>

</head>

<body>

<div class="container">

<h1>💖 Bestie Day Surprise 💖</h1>

<div id="countdown"></div>

<div id="surprise">

<h1>Happy Bestie Day Princess 🌸❤️</h1>

<h2>💌 Dear Princess 💌</h2>

<p style="font-size:22px;">
Thank you for every laugh, every memory,
every conversation and every smile.

You make life brighter and happier.

Happy Bestie Day ❤️🌸
</p>

<div class="gallery">
<img src="/static/photo1.jpg">
<img src="/static/photo2.jpg">
<img src="/static/photo3.jpg">
<img src="/static/photo4.jpeg">
<img src="/static/photo5.jpeg">
</div>

<h2 style="margin-top:30px;">
✨ Forever Best Friends ✨
</h2>

<h3>
- Pranshu 💖
</h3>

</div>

</div>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)