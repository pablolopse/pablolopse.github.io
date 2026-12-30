"""Spanish text for the site. Images, links and order come from data.py."""

PROFILE = {
    "tagline": "De la física a las finanzas. Máster en Ingeniería Financiera e Innovación.",
    "bio": (
        "Graduado en Física por la Universidad de Salamanca, en camino hacia las finanzas con el "
        "Máster en Ingeniería Financiera e Innovación del Instituto BME. Formación en física "
        "computacional y estadística, aplicada ahora a la microestructura de mercado, la "
        "valoración de derivados y la modelización estocástica."
    ),
    "cv_pdf": "cv_es.pdf",
}

PROJECTS = {
    "lbo": {
        "name": "LBO de Inditex: valoración, estructura de deuda y rentabilidad del fondo",
        "repo": "https://github.com/pablolopse/inditex-lbo/blob/main/es/README.md",
        "tags": ["Finanzas corporativas", "LBO", "Valoración", "Modelización financiera", "Excel"],
        "summary": (
            "Compra apalancada académica de Inditex: valoración de entrada, deuda sénior en tres "
            "tramos con barrido de caja y covenants, y rentabilidad del fondo en cuatro escenarios "
            "de crecimiento. La pregunta es si un fondo de capital riesgo podría pagar el precio de "
            "mercado más una prima y aun así llegar a una TIR del 20 %. Trabajo en equipo (3 "
            "personas), MEFI. Operación hipotética, sin relación con Inditex."
        ),
        "results": [
            "Entrada a 18,1x EBITDA (EV de 203.700 M€) con 4,0x de deuda sénior.",
            "Caso base: TIR del 11,1 % y MoM de 1,69x con salida a 18x en 2031, muy por debajo del objetivo del 20 %.",
            "Subir la deuda de 4,0x a 5,0x solo añade 0,2 puntos de TIR en el caso base; salir a 16x la baja al 8,3 %.",
        ],
        "table": {
            "title": "TIR del fondo con 4,0x de deuda sénior",
            "corner": "Crecimiento de ventas",
            "span": "EV/EBITDA de salida, 2031",
            "note": "Caso base destacado. Ninguna combinación llega al objetivo del 20 %.",
            "rows": ["3 %", "5 %", "7 % (base)", "10 %, decreciente"],
        },
        "hero_caption": "TIR del fondo según el crecimiento de ventas y el múltiplo de salida.",
        "secondary_caption": "TIR del fondo según la estructura de deuda, con intereses deducibles hasta el 30 % del EBITDA.",
    },
    "yieldcurve": {
        "name": "Curva de tipos de la zona euro: PCA y cambios de régimen",
        "repo": "https://github.com/pablolopse/euro-yield-curve-pca/blob/main/es/README.md",
        "tags": ["Python", "scikit-learn", "Renta fija", "PCA", "Clustering"],
        "summary": (
            "PCA de los cambios diarios de la curva al contado AAA de la zona euro del BCE (11 "
            "plazos, de 2004 a 2026). Después, k-means separa la historia en regímenes y una prueba "
            "fuera de muestra comprueba si conocer el régimen ayuda a cubrir una posición a 10 años. "
            "Trabajo en equipo (2 personas), MEFI, ampliado después."
        ),
        "results": [
            "Tres factores (nivel, pendiente y curvatura) explican el 94,8 % de la varianza.",
            "Los regímenes cambian en febrero de 2009, julio de 2014 y octubre de 2022. El covid no aparece como cambio.",
            "Cubrir solo con datos del mismo régimen elimina el 71,5 % del riesgo, menos que el 76,0 % que se obtiene con toda la historia.",
        ],
        "hero_caption": "Curva media en cada régimen encontrado por k-means.",
        "secondary_caption": "Cargas de los tres primeros componentes principales, muestra completa.",
    },
    "orderbook": {
        "name": "Predicción con datos de libro de órdenes mediante redes neuronales",
        "tags": ["Python", "Keras/TensorFlow", "Microestructura de mercado"],
        "summary": (
            "Una red neuronal prealimentada predice la dirección a corto plazo del precio medio a "
            "partir de los precios y volúmenes de varios niveles del libro de órdenes y del flujo de "
            "órdenes reciente. Se compara con regresiones logísticas lineal y cuadrática."
        ),
        "results": [
            "Red regularizada: 77,3 % de acierto fuera de muestra (F1 del 76,4 %) sobre 10.000 filas reservadas.",
            "Regresión logística lineal: 71,7 %. Regresión logística cuadrática: 73,4 %.",
            "Reproducción independiente del acierto de 0,7733 indicado en el notebook original (0,7734 obtenido).",
        ],
        "hero_caption": "Acierto fuera de muestra de los cinco modelos.",
        "secondary_caption": "Curvas de entrenamiento: un caso inestable, uno con sobreajuste y el modelo final regularizado con dropout.",
    },
    "options": {
        "name": "Valoración de opciones: Black-Scholes, difusión con saltos y opciones dependientes de la trayectoria",
        "tags": ["Python", "Montecarlo", "EDP", "Reducción de varianza", "Valoración de derivados"],
        "summary": (
            "Valora opciones europeas, americanas y asiáticas de siete formas: fórmulas cerradas de "
            "Black-Scholes y de Merton con saltos, árbol binomial CRR, diferencias finitas "
            "explícitas, Montecarlo de Longstaff-Schwartz y un Montecarlo con variables antitéticas, "
            "con griegas analíticas. El tipo sin riesgo se toma en vivo del bono del Tesoro de EE. UU. a 10 años."
        ),
        "results": [
            "Black-Scholes: 10,42. Americana binomial: 10,41. Americana por diferencias finitas: 10,41. "
            "Americana LSM: 10,28 (spot = strike = 100, T = 1 año, σ = 0,20).",
            "Las variables antitéticas reducen el error estándar en torno a un 30 % con el mismo número "
            "de trayectorias, lo que equivale a duplicarlas sin coste.",
            "La call asiática de media aritmética converge a ≈5,85, por debajo de los 10,43 de la "
            "europea, como corresponde a la menor volatilidad efectiva de un pago promediado.",
        ],
        "hero_caption": "Comparación de modelos: Black-Scholes, difusión con saltos, binomial, EDP y LSM.",
        "secondary_caption": "Montecarlo con variables antitéticas: en torno a un 30 % menos de error estándar con cualquier número de trayectorias.",
    },
    "skyrmion": {
        "name": "Carga topológica y escritura de skyrmiones con excitaciones realistas",
        "tags": ["MuMax3", "Micromagnetismo", "Simulación estocástica", "Máxima verosimilitud", "Física estadística"],
        "summary": (
            "Artículo de investigación para el premio GEFES para estudiantes de la Real Sociedad "
            "Española de Física (RSEF), dirigido por Felipe García Sánchez. Simula cómo un pulso de "
            "campo combinado con una caída local de la anisotropía escribe un skyrmion en una capa "
            "fina de tipo Pt/Co, y mide cómo cambia la barrera de energía con el campo."
        ),
        "results": [
            "En 500 simulaciones estocásticas a 300 K, la probabilidad de escritura sigue un proceso "
            "de tasa constante y ln τ es lineal en el campo (R² = 0,993).",
            "La barrera de nucleación baja 300 meV/T entre 100 y 400 mT. La misma malla de puntos a "
            "T = 0 no escribe nada.",
            "La barrera absoluta depende de la malla de simulación. En su pendiente con el campo no se "
            "detecta esa dependencia, aunque la prueba solo usa dos amplitudes.",
        ],
        "hero_caption": "Probabilidad de escritura según la duración del pulso, y tiempo característico según el campo.",
        "secondary_caption": "Escritura a 400 mT y 300 K: estado inicial, último instante antes de que cambie la carga y skyrmion.",
    },
    "ising": {
        "name": "Simulación Montecarlo del modelo de Ising en 2D",
        "tags": ["Fortran", "Montecarlo", "Física estadística"],
        "summary": (
            "Implementación propia en Fortran de tres algoritmos de Montecarlo (Metropolis, baño "
            "térmico de Glauber y clúster de Wolff) para el modelo de Ising en 2D, con la que se "
            "estudian la ralentización crítica, la ergodicidad de los algoritmos y la transición de "
            "fase ferromagnética."
        ),
        "results": [
            "El escalado de tamaño finito (cruces del cumulante de Binder) sitúa la temperatura "
            "crítica a un ~0,15 % de la solución exacta de Onsager (2,26919).",
            "Metropolis: Tc = 2,27259. Glauber: Tc = 2,26932. Wolff: Tc = 2,27196.",
            "La capacidad calorífica y la susceptibilidad se hacen más agudas cerca de Tc al crecer el "
            "tamaño L, la señal de tamaño finito propia de una transición de fase continua.",
        ],
        "hero_caption": "Cruce del cumulante de Binder, con el que se obtiene la temperatura crítica.",
        "secondary_caption": "Energía por espín según la temperatura, para varios tamaños.",
    },
    "ljliquids": {
        "name": "Fluido de Lennard-Jones: g(r) con Montecarlo y teoría de líquidos",
        "tags": ["Fortran", "Montecarlo", "Física estadística", "Teoría de líquidos"],
        "summary": (
            "Función de distribución radial g(r) de un fluido de Lennard-Jones calculada por dos vías "
            "independientes: una simulación Montecarlo de Metropolis en 3D y una solución iterativa de "
            "Ornstein-Zernike con las clausuras de Percus-Yevick e Hypernetted-Chain. Se comparan "
            "teoría y simulación en estados de gas, casi críticos y de líquido. Trabajo en equipo para "
            "la asignatura de Física Estadística Avanzada."
        ),
        "results": [
            "Gas (ρ* = 0,05, T* = 0,95): las clausuras PY y HNC coinciden casi exactamente con "
            "Montecarlo (RMSE de 0,017 y 0,029).",
            "Líquido (ρ* = 0,75, T* = 0,95): las dos clausuras sobrestiman la primera capa de "
            "coordinación, un fallo conocido de las ecuaciones integrales a alta densidad que aquí se "
            "reproduce cuantitativamente (RMSE de 0,075 en HNC y 0,084 en PY).",
            "Las curvas g(r) con el potencial completo y con el cortado y desplazado casi se superponen "
            "en el mismo estado, así que el corte apenas afecta a la estructura local.",
        ],
        "hero_caption": "g(r) teórica y de Montecarlo en el líquido: las clausuras sobrestiman el primer pico.",
        "secondary_caption": "Potencial completo frente a cortado y desplazado: g(r) casi idéntica en el mismo estado.",
    },
    "nuclear": {
        "name": "Laboratorio de espectroscopía nuclear",
        "tags": ["Fortran", "Python", "Física nuclear"],
        "summary": (
            "Código de análisis de dos prácticas universitarias de física nuclear: un experimento de "
            "coincidencias de dispersión Compton y espectroscopía de rayos gamma (detectores NaI y "
            "HPGe). Una rutina propia en Fortran ajusta picos gaussianos en espectros multicanal "
            "linealizando el ajuste con una transformación logarítmica a parábola."
        ),
        "results": [
            "Pico de calibración del K-40 (1460,8 keV): centroide en el canal 206,37, FWHM de 8,67 "
            "canales y área de 88.664,8 cuentas, con el ajuste en Fortran reproducido exactamente.",
            "Pico del espectro de Mg-4 sin fondo: centroide en el canal 19,46 y FWHM de 2,99 canales, "
            "igual al repetirlo de forma independiente.",
        ],
        "hero_caption": "Espectro gamma de la muestra Mg-4 tras restar el fondo.",
        "secondary_caption": "Espectro de caracterización del experimento de coincidencias Compton (Co-60).",
    },
}

EDUCATION = [
    {
        "school": "Instituto BME, Madrid",
        "degree": "Máster en Ingeniería Financiera e Innovación",
        "period": "Sep 2026 – Jun 2027 (previsto)",
        "details": [
            "Finanzas corporativas, valoración, estructuración de deuda, matemática financiera y machine learning.",
            "Asignaturas principales impartidas por profesionales del sector.",
        ],
    },
    {
        "school": "Universidad de Salamanca",
        "degree": "Grado en Física",
        "period": "Sep 2022 – Jul 2026",
        "details": [
            "Matrícula de Honor en Física Computacional y Física Estadística.",
            "Asignaturas: Métodos Numéricos, Ecuaciones Diferenciales, Física Estadística, Mecánica Cuántica.",
        ],
    },
    {
        "school": "Imperial College London",
        "degree": "Summer School en Machine Learning, Estadística y Sistemas de Trading",
        "period": "Jun 2025 – Jul 2025",
        "details": [
            "Programa selectivo que combina machine learning, procesos estocásticos y modelización cuantitativa de los mercados financieros.",
        ],
    },
]

EXPERIENCE = [
    {
        "role": "Interim Quant Analyst",
        "org": "Coral Homes / Lone Star Funds",
        "location": "Madrid",
        "period": "Jul 2025 – Sep 2025",
        "details": [
            "Análisis de la demanda de activos de una cartera granular de suelo REO, estructurando todas las transacciones desde 2022.",
            "Construcción y comparación de modelos de previsión para apoyar la desinversión, contrastando robustez y sensibilidades.",
            "Presentación de resultados, metodología y limitaciones de los modelos al equipo.",
        ],
    },
    {
        "role": "Desarrollador de software freelance",
        "org": "Por cuenta propia",
        "location": "",
        "period": "Feb 2022 – Actualidad",
        "details": [
            "Automatizaciones, pipelines de análisis de datos e infraestructura backend para clientes de tecnología y finanzas.",
            "Diseño de soluciones escalables con Python, SQL y AWS; mejora de más del 40 % en la capacidad de procesamiento de datos.",
        ],
    },
    {
        "role": "Lead Software Engineer",
        "org": "ViralPlan",
        "location": "Barcelona",
        "period": "Feb 2023 – Ene 2024",
        "details": [
            "Dirección de 3 ingenieros en herramientas internas que semiautomatizaban planes de contenido para empresas cliente.",
            "Reducción del 35 % en la latencia de la API mediante análisis y optimización del código en producción.",
        ],
    },
    {
        "role": "Algorithmic Trading Developer",
        "org": "Smart Crypto",
        "location": "Barcelona",
        "period": "Oct 2022 – May 2023",
        "details": [
            "Desarrollo de un sistema de trading algorítmico de futuros cripto en OKX, operando en real.",
            "Sincronización de órdenes en ~60 cuentas para que las ejecuciones fueran justas entre ellas sin mover el precio.",
        ],
    },
    {
        "role": "Full Stack Engineer",
        "org": "BISITE Research Group, Universidad de Salamanca",
        "location": "Salamanca",
        "period": "Sep 2020 – Ene 2022",
        "details": [
            "Pipelines de datos y aplicaciones web para proyectos de investigación en IA e IoT.",
        ],
    },
]

AWARDS = [
    "Premio GEFES de Investigación para Estudiantes, Real Sociedad Española de Física (2026)",
    "Premio Magna Cum Laude al Talento Joven, 2.º puesto en Ciencias, Universidad de Salamanca (2025)",
]

SKILLS = {
    "Finanzas": ["Análisis de estados financieros", "Modelos LBO", "Estructuración de deuda", "Valoración", "Curvas de tipos", "Valoración de derivados"],
    "Programación y herramientas": ["Excel", "Python (NumPy, Pandas, scikit-learn, TensorFlow/Keras)", "Fortran", "C++", "SQL", "Git", "AWS", "Docker"],
    "Métodos cuantitativos": ["Teoría de la probabilidad", "Cálculo estocástico", "Métodos de Montecarlo", "Optimización", "Series temporales", "Teoría de juegos"],
    "Idiomas": ["Español (nativo)", "Inglés (profesional completo)", "Francés (básico)", "Italiano (básico)"],
}

INTERESTS = [
    "Voluntario y mentor en Pyfano, en apoyo a niños con cáncer.",
    "Jugador de póker rentable, especializado en formatos 3-max Hyper-Turbo (Spin & Go).",
    "Jugador de ajedrez, con especial interés en la teoría de juegos.",
    "Jugador de dardos en liga local, jinete y criador de caballos (Yeguada Alora).",
]
