from flask import Flask, render_template, request, jsonify
import rsa
import os

app = Flask(__name__)

# Cargar llaves
def obtener_llaves():
    with open("public_key1.pem", "rb") as f:
        pub_key = rsa.PublicKey.load_pkcs1(f.read())
    with open("private_key1.pem", "rb") as f:
        priv_key = rsa.PrivateKey.load_pkcs1(f.read())
    return pub_key, priv_key

pub_key, priv_key = obtener_llaves()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/firmar", methods=["POST"])
def firmar():
    if "archivo" not in request.files:
        return jsonify({"exito": False, "mensaje": "No se seleccionó ningún archivo."})
    
    file = request.files["archivo"]
    if file.filename == "":
        return jsonify({"exito": False, "mensaje": "Archivo no válido."})

    try:
        contenido = file.read()
        
        # FIRMAR: Usamos rsa.sign() con la clave PRIVADA y el algoritmo SHA-256
        firma = rsa.sign(contenido, priv_key, 'SHA-256')
        
        # Guardar archivo de firma (.bin)
        with open("firma_documento.bin", "wb") as f_out:
            f_out.write(firma)
            
        return jsonify({
            "exito": True, 
            "mensaje": f"El documento '{file.filename}' ha sido firmado correctamente."
        })
    except Exception as e:
        return jsonify({"exito": False, "mensaje": f"Error al firmar: {str(e)}"})

@app.route("/verificar", methods=["POST"])
def verificar():
    if "archivo" not in request.files:
        return jsonify({"exito": False, "mensaje": "No se seleccionó ningún archivo."})

    file = request.files["archivo"]
    if file.filename == "":
        return jsonify({"exito": False, "mensaje": "Archivo no válido."})

    if not os.path.exists("firma_documento.bin"):
        return jsonify({"exito": False, "mensaje": "No existe un archivo de firma guardado ('firma_documento.bin'). Firmar primero."})

    try:
        contenido = file.read()

        with open("firma_documento.bin", "rb") as f_in:
            firma_guardada = f_in.read()

        # VERIFICAR: rsa.verify() utiliza la clave PÚBLICA
        # Devuelve el nombre del hash ('SHA-256') si es válido, o lanza rsa.VerificationError si fue alterado
        rsa.verify(contenido, firma_guardada, pub_key)

        return jsonify({
            "valido": True, 
            "mensaje": "La firma es VÁLIDA. El documento no ha sido alterado."
        })
    except rsa.VerificationError:
        return jsonify({
            "valido": False, 
            "mensaje": "La firma NO es válida. El documento/imagen ha sido alterado."
        })
    except Exception as e:
        return jsonify({
            "valido": False, 
            "mensaje": f"Error al verificar: {str(e)}"
        })

if __name__ == "__main__":
    app.run(debug=True, port=5000)