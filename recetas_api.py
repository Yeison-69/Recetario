from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
import random
from pydantic import BaseModel
from typing import Optional
from pydantic import BaseModel

app = FastAPI(title="API de Recetario")

# "Base de datos" simulada
recetas_db = {
    1: {
        "nombre": "Panqueques",
        "ingredientes": ["1 taza de harina de trigo (aprox. 125 g)", 
                         "1 taza de leche (250 ml)", 
                         "1 huevo grande", 
                         "2 cucharadas de azúcar", 
                         "1 cucharada de mantequilla derretida (más un poquito para la sartén)",
                         "1 cucharadita de polvo de hornear",
                         "1 pizca de sal",
                         "Opcional: 1 cucharadita de esencia de vainilla"],
        "instrucciones": "Mezcla en un bowl 1 taza de harina, 1 cucharadita de polvo de hornear, 2 cucharadas de azúcar y una pizca de sal; en otro bowl bate 1 huevo con 1 taza de leche, 1 cucharada de mantequilla derretida y, si quieres, un poco de vainilla; junta ambas mezclas y revuelve lo justo hasta tener una masa homogénea, calienta una sartén antiadherente a fuego medio con un poco de mantequilla, vierte un cucharón de masa, espera a que aparezcan burbujas en la superficie, da la vuelta y cocina un minuto más, repite con el resto y sirve los panqueques calientes con miel, frutas o lo que más te guste"
    },
    2: {
        "nombre": "Burrito",
        "ingredientes": ["1 tortilla de harina grande",
                        "75 g de carne molida o pollo en tiras", 
                        "2 cucharadas de arroz cocido",
                        "2 cucharadas de fríjoles cocidos",
                        "2 cucharadas de queso rallado",
                        "2 rodajas de tomate en cubitos",
                        "Un poco de lechuga picada",
                        "1 cucharadita de cebolla picada",
                        "½ diente de ajo picado",
                        "1 cucharadita de aceite",
                        "Sal, pimienta y un toque de comino o paprika al gusto",
                        ],
        "instrucciones": "Calienta el aceite en una sartén, sofríe la cebolla y el ajo, añade la carne y cocínala hasta que esté dorada, luego agrega los fríjoles y el arroz, condimenta y mezcla bien; calienta la tortilla en una sartén limpia, coloca en el centro la mezcla de carne, añade queso, tomate y lechuga, dobla los lados y enrolla con firmeza; sirve caliente con salsa o guacamole al gusto"
    },
    3: {
        "nombre": "Arroz con pollo (4 porciones)",
        "ingredientes": ["2 tazas de arroz",
                        "2 pechugas de pollo en trozos (o muslos deshuesados)", 
                        "1 cebolla picada",
                        "2 dientes de ajo picados",
                        "1 pimentón rojo o verde en tiras",
                        "1 zanahoria en cubitos",
                        "½ taza de arvejas (pueden ser congeladas)",
                        "2 cucharadas de aceite o mantequilla",
                        "4 tazas de caldo de pollo",
                        "Sal, pimienta, comino y color (achiote o cúrcuma) al gusto",
                        "Opcional: cilantro o perejil para decorar",
                        ],
        "instrucciones": "En una olla grande sofríe la cebolla, el ajo, el pimentón y la zanahoria en aceite, agrega el pollo y dóralo bien; añade el arroz, mezcla todo y condimenta con sal, pimienta y un poquito de comino y color; vierte el caldo caliente, mezcla, agrega las arvejas y deja cocinar a fuego medio-bajo tapado hasta que el arroz esté seco y cocido; deja reposar 5 minutos, esponja con un tenedor y sirve decorado con cilantro fresco"
    },
    4: {
        "nombre": "frijoles rancheros (4 porciones)",
        "ingredientes": ["2 tazas de fríjoles rojos o pintos (remojados desde la noche anterior)",
                        "4 tazas de agua", 
                        "1 cebolla grande picada",
                        "2 dientes de ajo picados",
                        "1 tomate maduro en cubitos (o ½ taza de puré de tomate)",
                        "½ pimentón rojo o verde en cubitos",
                        "1 zanahoria en cubitos",
                        "2 cucharadas de aceite o manteca",
                        "Sal, pimienta, comino y laurel (1 hoja)",
                        "Opcional: chorizo, tocino o costilla para un sabor más fuerte",
                        ],
        "instrucciones": "Cocina los fríjoles en una olla con el agua y la hoja de laurel hasta que estén blandos (si usas olla a presión, unos 40 min); aparte sofríe en aceite la cebolla, el ajo, el tomate, el pimentón y la zanahoria hasta que se haga un guiso, agrega sal, pimienta y comino; incorpora ese guiso a la olla de fríjoles y deja hervir a fuego bajo unos minutos para que se integren los sabores; si lo deseas, añade chorizo o carne y cocina un rato más; sirve caliente con arroz blanco, aguacate y arepa o pan al lado"
    },

}
   

# Modelo para validación de datos
class Receta(BaseModel):
    nombre: str
    ingredientes: list[str]
    instrucciones: str


# 1. Mostrar todas las recetas en HTML con estilo tipo "card"
@app.get("/recetas", response_class=HTMLResponse)
def mostrar_recetas():
    html_content = """
    <html>
        <head>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background-color: #fdf6e3;
                    margin: 20px;
                }
                h1 {
                    color: #2c3e50;
                    text-align: center;
                }
                .card {
                    background: #fff;
                    border: 2px solid #f39c12;
                    border-radius: 10px;
                    padding: 20px;
                    margin: 15px auto;
                    width: 80%;
                    box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
                }
                h2 {
                    color: #e67e22;
                }
                ul {
                    margin-left: 20px;
                }
                hr {
                    border: none;
                    border-top: 1px solid #ccc;
                    margin: 15px 0;
                }
            </style>
        </head>
        <body>
            <h1>📖 Recetario</h1>
    """

    for id, receta in recetas_db.items():
        html_content += f"""
        <div class="card">
            <h2>{receta['nombre']}</h2>
            <h4>🍴 Ingredientes:</h4>
            <ul>
        """
        for ing in receta["ingredientes"]:
            html_content += f"<li>{ing}</li>"
        
        html_content += f"""
            </ul>
            <p><b>📝 Instrucciones:</b> {receta['instrucciones']}</p>
        </div>
        """

    html_content += "</body></html>"
    return html_content




@app.post("/recetas", response_class=JSONResponse)
def agregar_receta(receta: Receta):
    nuevo_id = max(recetas_db.keys(), default=0) + 1
    recetas_db[nuevo_id] = receta.dict()
    return {"msg": "Receta agregada", "id": nuevo_id, "receta": receta.dict()}



@app.put("/recetas/{receta_id}", response_class=JSONResponse)
def modificar_receta(receta_id: int, receta: Receta):
    if receta_id not in recetas_db:
        raise HTTPException(status_code=404, detail="Receta no encontrada")
    recetas_db[receta_id] = receta.dict()
    return {"msg": "Receta actualizada", "receta": receta.dict()}

class RecetaUpdate(BaseModel):
    ingredientes: Optional[list[str]] = None
    instrucciones: Optional[str] = None

@app.patch("/recetas/{receta_id}", response_class=JSONResponse)
def actualizar_receta(receta_id: int, receta_update: RecetaUpdate):
    if receta_id not in recetas_db:
        raise HTTPException(status_code=404, detail="Receta no encontrada")
    if receta_update.ingredientes:
        recetas_db[receta_id]["ingredientes"] = receta_update.ingredientes
    if receta_update.instrucciones:
        recetas_db[receta_id]["instrucciones"] = receta_update.instrucciones
    return {"msg": "Receta modificada", "receta": recetas_db[receta_id]}



@app.delete("/recetas/{receta_id}", response_class=JSONResponse)
def eliminar_receta(receta_id: int):
    if receta_id not in recetas_db:
        raise HTTPException(status_code=404, detail="Receta no encontrada")
    receta_eliminada = recetas_db.pop(receta_id)
    return {"msg": "Receta eliminada", "receta": receta_eliminada}



# Extra: sugerencia del chef 
@app.get("/recetas/del-dia", response_class=HTMLResponse)
def receta_del_dia():
    if not recetas_db:
        return "<h2>No hay recetas disponibles 😢</h2>"
    receta_id = random.choice(list(recetas_db.keys()))
    receta = recetas_db[receta_id]

    html = f"""
    <html>
        <head>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background-color: #fdf6e3;
                    margin: 20px;
                }}
                .card {{
                    background: #fff;
                    border: 2px solid #f39c12;
                    border-radius: 10px;
                    padding: 20px;
                    width: 70%;
                    margin: 20px auto;
                    box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
                }}
                h1 {{
                    text-align: center;
                    color: #2c3e50;
                }}
                h2 {{
                    color: #e67e22;
                }}
                ul {{
                    margin-left: 20px;
                }}
            </style>
        </head>
        <body>
            <h1>👨‍🍳 Sugerencia del Chef</h1>
            <div class="card">
                <h2>{receta['nombre']}</h2>
                <h4>🍴 Ingredientes:</h4>
                <ul>
    """

    for ing in receta["ingredientes"]:
        html += f"<li>{ing}</li>"

    html += f"""
                </ul>
                <p><b>📝 Instrucciones:</b> {receta['instrucciones']}</p>
            </div>
        </body>
    </html>
    """
    return HTMLResponse(content=html)
