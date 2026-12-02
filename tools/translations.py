# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The skill's texts and unit words in the Emkay languages it was missing -
Portuguese (Brazil), Catalan, Galician and Basque - written into locale/.
Run scripts/make_unit_entities.py afterwards for to_unit.entity.

    python tools/translations.py

Machine-assisted, the same cautious way as the es-ES and pt-PT first passes:
miles and pounds are left out (_never_map) rather than guessed, and
'cv' is metric horsepower. Corrections are welcome, here or through OVOS
Translate.
"""
import json
from pathlib import Path

LOCALE = Path(__file__).resolve().parents[1] / "locale"

COMMON = {
    "temperature": {"celsius": "degC", "fahrenheit": "degF", "kelvin": "kelvin"},
    "force": {"newton": "newton"},
    "computer": {"bit": "bit", "byte": "byte", "kilobyte": "kilobyte", "megabyte": "megabyte",
                 "gigabyte": "gigabyte", "terabyte": "terabyte"},
    "light": {"lux": "lux"},
}


def aliases(note, never, **categories):
    out = {"_notes": [note], "_never_map": never}
    for name in ("length", "mass", "temperature", "time", "speed", "area", "volume", "angle", "density",
                 "pressure", "force", "energy", "power", "torque", "acceleration", "concentration",
                 "computer", "flow", "light"):
        out[name] = categories.get(name) or COMMON[name]
    return out


T = {}

T["pt-BR"] = {
    "unit_aliases.json": aliases(
        "Machine-translated first pass from pt-PT with Brazilian spellings (quilômetro, grama, quilowatt-hora); "
        "'milha' and 'libra' are not mapped, as in pt-PT.", ["milha", "libra"],
        length={"centímetro": "cm", "cm": "cm", "milímetro": "mm", "mm": "mm", "metro": "m", "m": "m",
                "quilômetro": "km", "quilómetro": "km", "km": "km", "polegada": "in", "pé": "ft"},
        mass={"grama": "g", "g": "g", "miligrama": "mg", "mg": "mg", "quilograma": "kg", "quilo": "kg",
              "kg": "kg", "tonelada": "metric_ton", "toneladas": "metric_ton"},
        time={"segundo": "second", "segundos": "second", "minuto": "minute", "minutos": "minute", "hora": "hour",
              "horas": "hour", "dia": "day", "dias": "day", "semana": "week", "semanas": "week",
              "ano": "year", "anos": "year"},
        speed={"metro por segundo": "m/s", "quilômetro por hora": "km/h", "nó": "knot"},
        area={"metro quadrado": "m**2", "quilômetro quadrado": "km**2", "hectare": "hectare"},
        volume={"litro": "liter", "mililitro": "milliliter", "decilitro": "deciliter",
                "colher de sopa": "tablespoon", "colher de chá": "teaspoon"},
        angle={"grau": "degree", "radiano": "radian"},
        density={"quilograma por metro cúbico": "kg/m**3", "grama por centímetro cúbico": "g/cm**3",
                 "grama por mililitro": "g/mL"},
        pressure={"pascal": "pascal", "quilopascal": "kPa", "bar": "bar", "atmosfera": "atm"},
        energy={"joule": "joule", "quilojoule": "kilojoule", "caloria": "calorie", "quilocaloria": "kilocalorie",
                "quilowatt-hora": "kilowatt_hour"},
        power={"watt": "watt", "quilowatt": "kilowatt", "cavalo-vapor": "metric_horsepower", "cv": "metric_horsepower"},
        torque={"newton metro": "newton*meter"},
        acceleration={"metro por segundo ao quadrado": "m/s**2", "gravidade": "standard_gravity"},
        concentration={"mol por litro": "mol/L", "por cento": "percent"},
        flow={"litro por minuto": "liter/minute", "metro cúbico por hora": "m**3/hour"}),
    "conversion_failed.dialog": ["algo deu errado com essa conversão, desculpe"],
    "conversion_result.dialog": ["{value} {from_unit} são {result} {to_unit}"],
    "convert.intent": ["converta {quantity} para {to_unit}", "quantos {to_unit} são {quantity}", "quanto é {quantity} em {to_unit}"],
    "convert_last.intent": ["quanto é isso em {to_unit}", "quantos {to_unit} são isso", "converta isso para {to_unit}"],
    "incompatible_units.dialog": ["não consigo converter entre {from_unit} e {to_unit}, não são o mesmo tipo de unidade"],
    "nothing_to_convert.dialog": ["não ouvi nenhum número recente para converter"],
    "unit_not_understood.dialog": ["ainda não conheço essa unidade"],
    "_skill": {"name": "Conversor de unidades",
               "description": "Um conversor de unidades - comprimento, peso, volume, temperatura, velocidade e mais, por voz. Totalmente offline.",
               "examples": ["converta 5 quilômetros para metros", "quantos gramas são 2 quilos", "quanto é 30 graus celsius em fahrenheit"]},
}

T["ca-ES"] = {
    "unit_aliases.json": aliases(
        "Machine-translated first pass; 'milla' and 'lliura' are not mapped (regional/ambiguous), "
        "'cv' is metric horsepower.", ["milla", "lliura"],
        length={"centímetre": "cm", "cm": "cm", "mil·límetre": "mm", "mm": "mm", "metre": "m", "m": "m",
                "quilòmetre": "km", "km": "km", "polzada": "in", "peu": "ft"},
        mass={"gram": "g", "g": "g", "mil·ligram": "mg", "mg": "mg", "quilogram": "kg", "quilo": "kg",
              "kg": "kg", "tona": "metric_ton", "tones": "metric_ton"},
        time={"segon": "second", "segons": "second", "minut": "minute", "minuts": "minute", "hora": "hour",
              "hores": "hour", "dia": "day", "dies": "day", "setmana": "week", "setmanes": "week",
              "any": "year", "anys": "year"},
        speed={"metre per segon": "m/s", "quilòmetre per hora": "km/h", "nus": "knot"},
        area={"metre quadrat": "m**2", "quilòmetre quadrat": "km**2", "hectàrea": "hectare"},
        volume={"litre": "liter", "mil·lilitre": "milliliter", "decilitre": "deciliter",
                "cullerada": "tablespoon", "culleradeta": "teaspoon"},
        angle={"grau": "degree", "radiant": "radian"},
        density={"quilogram per metre cúbic": "kg/m**3", "gram per centímetre cúbic": "g/cm**3",
                 "gram per mil·lilitre": "g/mL"},
        pressure={"pascal": "pascal", "quilopascal": "kPa", "bar": "bar", "atmosfera": "atm"},
        energy={"joule": "joule", "quilojoule": "kilojoule", "caloria": "calorie", "quilocaloria": "kilocalorie",
                "quilowatt hora": "kilowatt_hour"},
        power={"watt": "watt", "quilowatt": "kilowatt", "cavall de vapor": "metric_horsepower", "cv": "metric_horsepower"},
        torque={"newton metre": "newton*meter"},
        acceleration={"metre per segon al quadrat": "m/s**2", "gravetat": "standard_gravity"},
        concentration={"mol per litre": "mol/L", "per cent": "percent"},
        flow={"litre per minut": "liter/minute", "metre cúbic per hora": "m**3/hour"}),
    "conversion_failed.dialog": ["alguna cosa ha anat malament amb aquesta conversió, ho sento"],
    "conversion_result.dialog": ["{value} {from_unit} són {result} {to_unit}"],
    "convert.intent": ["converteix {quantity} a {to_unit}", "quants {to_unit} són {quantity}", "què són {quantity} en {to_unit}"],
    "convert_last.intent": ["què és això en {to_unit}", "quants {to_unit} són això", "converteix-ho a {to_unit}"],
    "incompatible_units.dialog": ["no puc convertir entre {from_unit} i {to_unit}, no són el mateix tipus d'unitat"],
    "nothing_to_convert.dialog": ["no he sentit cap número recent per convertir"],
    "unit_not_understood.dialog": ["encara no conec aquesta unitat"],
    "_skill": {"name": "Convertidor d'unitats",
               "description": "Un convertidor d'unitats - longitud, pes, volum, temperatura, velocitat i més, amb la veu. Totalment fora de línia.",
               "examples": ["converteix 5 quilòmetres a metres", "quants grams són 2 quilos", "què són 30 graus celsius en fahrenheit"]},
}

T["gl-ES"] = {
    "unit_aliases.json": aliases(
        "Machine-translated first pass; 'milla' and 'libra' are not mapped (regional/ambiguous), "
        "'cv' is metric horsepower.", ["milla", "libra"],
        length={"centímetro": "cm", "cm": "cm", "milímetro": "mm", "mm": "mm", "metro": "m", "m": "m",
                "quilómetro": "km", "km": "km", "polgada": "in", "pé": "ft"},
        mass={"gramo": "g", "g": "g", "miligramo": "mg", "mg": "mg", "quilogramo": "kg", "quilo": "kg",
              "kg": "kg", "tonelada": "metric_ton", "toneladas": "metric_ton"},
        time={"segundo": "second", "segundos": "second", "minuto": "minute", "minutos": "minute", "hora": "hour",
              "horas": "hour", "día": "day", "días": "day", "semana": "week", "semanas": "week",
              "ano": "year", "anos": "year"},
        speed={"metro por segundo": "m/s", "quilómetro por hora": "km/h", "nó": "knot"},
        area={"metro cadrado": "m**2", "quilómetro cadrado": "km**2", "hectárea": "hectare"},
        volume={"litro": "liter", "mililitro": "milliliter", "decilitro": "deciliter",
                "culler": "tablespoon", "cullerciña": "teaspoon"},
        angle={"grao": "degree", "radián": "radian"},
        density={"quilogramo por metro cúbico": "kg/m**3", "gramo por centímetro cúbico": "g/cm**3",
                 "gramo por mililitro": "g/mL"},
        pressure={"pascal": "pascal", "quilopascal": "kPa", "bar": "bar", "atmosfera": "atm"},
        energy={"joule": "joule", "quilojoule": "kilojoule", "caloría": "calorie", "quilocaloría": "kilocalorie",
                "quilovatio hora": "kilowatt_hour"},
        power={"vatio": "watt", "quilovatio": "kilowatt", "cabalo de vapor": "metric_horsepower", "cv": "metric_horsepower"},
        torque={"newton metro": "newton*meter"},
        acceleration={"metro por segundo ao cadrado": "m/s**2", "gravidade": "standard_gravity"},
        concentration={"mol por litro": "mol/L", "por cento": "percent"},
        flow={"litro por minuto": "liter/minute", "metro cúbico por hora": "m**3/hour"}),
    "conversion_failed.dialog": ["algo saíu mal con esa conversión, síntoo"],
    "conversion_result.dialog": ["{value} {from_unit} son {result} {to_unit}"],
    "convert.intent": ["converte {quantity} a {to_unit}", "cantos {to_unit} son {quantity}", "que son {quantity} en {to_unit}"],
    "convert_last.intent": ["que é iso en {to_unit}", "cantos {to_unit} son iso", "convérteo a {to_unit}"],
    "incompatible_units.dialog": ["non podo converter entre {from_unit} e {to_unit}, non son o mesmo tipo de unidade"],
    "nothing_to_convert.dialog": ["non escoitei ningún número recente para converter"],
    "unit_not_understood.dialog": ["aínda non coñezo esa unidade"],
    "_skill": {"name": "Conversor de unidades",
               "description": "Un conversor de unidades - lonxitude, peso, volume, temperatura, velocidade e máis, coa voz. Totalmente sen conexión.",
               "examples": ["converte 5 quilómetros a metros", "cantos gramos son 2 quilos", "que son 30 graos celsius en fahrenheit"]},
}

T["eu-ES"] = {
    "unit_aliases.json": aliases(
        "Machine-translated first pass; 'milia' and 'libra' are not mapped (ambiguous), "
        "'zp' is metric horsepower (zaldi-potentzia).", ["milia", "libra"],
        length={"zentimetro": "cm", "cm": "cm", "milimetro": "mm", "mm": "mm", "metro": "m", "m": "m",
                "kilometro": "km", "km": "km", "hazbete": "in", "oin": "ft"},
        mass={"gramo": "g", "g": "g", "miligramo": "mg", "mg": "mg", "kilogramo": "kg", "kilo": "kg",
              "kg": "kg", "tona": "metric_ton", "tonak": "metric_ton"},
        time={"segundo": "second", "segundoak": "second", "minutu": "minute", "minutuak": "minute",
              "ordu": "hour", "orduak": "hour", "egun": "day", "egunak": "day", "aste": "week",
              "asteak": "week", "urte": "year", "urteak": "year"},
        speed={"metro segundoko": "m/s", "kilometro orduko": "km/h", "korapilo": "knot"},
        area={"metro karratu": "m**2", "kilometro karratu": "km**2", "hektarea": "hectare"},
        volume={"litro": "liter", "mililitro": "milliliter", "dezilitro": "deciliter",
                "koilarakada": "tablespoon", "koilaratxokada": "teaspoon"},
        angle={"gradu": "degree", "radian": "radian"},
        density={"kilogramo metro kubiko bakoitzeko": "kg/m**3", "gramo zentimetro kubiko bakoitzeko": "g/cm**3",
                 "gramo mililitro bakoitzeko": "g/mL"},
        pressure={"pascal": "pascal", "kilopascal": "kPa", "bar": "bar", "atmosfera": "atm"},
        energy={"joule": "joule", "kilojoule": "kilojoule", "kaloria": "calorie", "kilokaloria": "kilocalorie",
                "kilowatt ordu": "kilowatt_hour"},
        power={"watt": "watt", "kilowatt": "kilowatt", "zaldi-potentzia": "metric_horsepower", "zp": "metric_horsepower"},
        torque={"newton metro": "newton*meter"},
        acceleration={"metro segundoko karratuan": "m/s**2", "grabitatea": "standard_gravity"},
        concentration={"mol litroko": "mol/L", "ehuneko": "percent"},
        flow={"litro minutuko": "liter/minute", "metro kubiko orduko": "m**3/hour"}),
    "conversion_failed.dialog": ["zerbait gaizki atera da bihurketa horrekin, barkatu"],
    "conversion_result.dialog": ["{value} {from_unit} = {result} {to_unit}"],
    "convert.intent": ["bihurtu {quantity} hona: {to_unit}", "zenbat {to_unit} dira {quantity}"],
    "convert_last.intent": ["zenbat da hori {to_unit} unitatean", "bihurtu hori {to_unit} unitatera"],
    "incompatible_units.dialog": ["ezin dut bihurtu {from_unit} eta {to_unit} artean, ez dira unitate mota berekoak"],
    "nothing_to_convert.dialog": ["ez dut bihurtzeko zenbaki berririk entzun"],
    "unit_not_understood.dialog": ["oraindik ez dut unitate hori ezagutzen"],
    "_skill": {"name": "Unitate bihurgailua",
               "description": "Unitate bihurgailu bat - luzera, pisua, bolumena, tenperatura, abiadura eta gehiago, ahotsez. Konexiorik gabe.",
               "examples": ["bihurtu 5 kilometro metro unitatera", "zenbat gramo dira 2 kilo"]},
}


def main():
    en = json.loads((LOCALE / "en-US" / "skill.json").read_text(encoding="utf-8"))
    for lang, files in T.items():
        folder = LOCALE / lang
        folder.mkdir(exist_ok=True)
        for name, value in files.items():
            if name.startswith("_"):
                continue
            if name.endswith(".json"):
                (folder / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            else:
                (folder / name).write_text("\n".join(value) + "\n", encoding="utf-8")
        meta = dict(en)
        meta.update(files["_skill"])
        (folder / "skill.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(lang, "done")


if __name__ == "__main__":
    main()
