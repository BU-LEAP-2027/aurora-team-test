from data import get_iss, get_place
from parts.country import country
from parts.height import height
from parts.position import position
from parts.read_at import read_at
from parts.speed import speed
from parts.sunlight import sunlight
from parts.world_map import world_map


def build_page(visitor):
    iss = get_iss()
    place = get_place(iss["latitude"], iss["longitude"])
    with open("style.css", encoding="utf-8") as file:
        style = file.read()

    return f"""<!DOCTYPE html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<style>{style}</style>
<h1>Where is the space station right now?</h1>
{position(iss)}
{speed(iss)}
{height(iss)}
{world_map(iss)}
{country(place)}
{sunlight(iss)}
{read_at(iss)}
"""
