from flask import Flask, render_template

app = Flask(__name__)

house_colours = {
    "artemis": "Green",
    "helios": "Red",
    "athena": "Purple",
    "poseidon": "Blue"
}

house_pts = {
    "artemis": 0,
    "helios": 100,
    "athena": 0,
    "poseidon": 0
}

analysed_text = []
visited_houses = []

@app.route("/")
def home():
    return "<h1>Hello World</h1>"

@app.route("/<text>")
def info(text):
    if text in house_colours:
        visited_houses.append(text)
        return render_template(
            "index.html",
            house=text, 
            house_colour=house_colours[text],
            house_pt=house_pts[text],
            visited_houses=visited_houses
        )
    else:
        length = len(text)
        num_digits = 0
        num_vowels = 0
        num_consonents = 0
        char_dict = {}
        if text != "favicon.ico":
            analysed_text.append(text)
        
        for char in text:
            if char.isdigit():
                num_digits += 1
            elif char.isalpha():
                if char.lower() in "aeiou":
                    num_vowels += 1
                else:
                    num_consonents += 1
            if char not in char_dict:
                char_dict[char] = 1
            else:
                char_dict[char] += 1

        return render_template("analyse.html", text=text,
                               length=length,
                               num_digits=num_digits,
                               num_vowels=num_vowels,
                               num_consonents=num_consonents,
                               char_dict=char_dict,
                               analysed_text=analysed_text)



if __name__ == "__main__":
    app.run()
