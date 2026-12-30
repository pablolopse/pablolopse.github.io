#!/usr/bin/env python3
"""Generates index.html (English) and es/index.html (Spanish).

Text lives in data.py and data_es.py; images, links and order come from
data.py. Run this locally, commit the generated pages and push.
"""
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

import data
import data_es

ROOT = Path(__file__).parent

UI = {
    "en": dict(
        lang="en", language="Language", sections="Sections", download="Download PDF",
        projects="Projects", experience="Experience", experience_long="Professional experience",
        education="Education", skills="Skills", awards="Awards", interests="Interests",
        awards_interests="Awards and interests", repo="View repository", paper="Read the paper (PDF)",
        show_debt="Show returns by debt structure", show_chart="Show second chart",
    ),
    "es": dict(
        lang="es", language="Idioma", sections="Secciones", download="Descargar PDF",
        projects="Proyectos", experience="Experiencia", experience_long="Experiencia profesional",
        education="Formación", skills="Aptitudes", awards="Premios", interests="Intereses",
        awards_interests="Premios e intereses", repo="Ver repositorio", paper="Leer el artículo (PDF, en inglés)",
        show_debt="Ver la TIR según la estructura de deuda", show_chart="Ver el segundo gráfico",
    ),
}


def spanish_projects():
    out = []
    for p in data.PROJECTS:
        es = dict(data_es.PROJECTS[p["slug"]])
        if "table" in p:
            table = {**p["table"], **es["table"]}
            table["rows"] = [
                (label, [v.replace(".", ",").replace("%", "\u00a0%") for v in values])
                for label, (_, values) in zip(es["table"]["rows"], p["table"]["rows"])
            ]
            es["table"] = table
        out.append({**p, **es})
    return out


def render(lang, root, preview=False):
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=True)
    es = lang == "es"
    src = data_es if es else data
    return env.get_template("index.html.j2").render(
        t=UI[lang],
        root=root,
        preview=preview,
        profile={**data.PROFILE, **data_es.PROFILE} if es else data.PROFILE,
        projects=spanish_projects() if es else data.PROJECTS,
        education=src.EDUCATION,
        experience=src.EXPERIENCE,
        awards=src.AWARDS,
        skills=src.SKILLS,
        interests=src.INTERESTS,
    )


def main():
    for lang, folder, root in (("en", ROOT, ""), ("es", ROOT / "es", "../")):
        folder.mkdir(exist_ok=True)
        out = folder / "index.html"
        out.write_text(render(lang, root), encoding="utf-8")
        print(f"Wrote {out}")


if __name__ == "__main__":
    main()
