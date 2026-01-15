from js import document, window

def convert():
    f = float(document.getElementById("f").value)
    c = (f - 32) * 5 / 9

    status = "Fever" if c > 37.8 else "Normal"

    document.getElementById("output").innerText = f"Celsius: {c:.2f} - {status}"

    window.convert = convert
    