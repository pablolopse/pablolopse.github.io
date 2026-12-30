PROFILE = {
    "name": "Pablo López Serna",
    "tagline": "Physicist → Finance. Master's in Financial Engineering & Innovation.",
    "bio": (
        "Physics graduate (University of Salamanca) moving into "
        "finance through a Master's in Financial Engineering and Innovation at Instituto BME. Background in "
        "computational and statistical physics, now applied to market microstructure, derivatives "
        "pricing, and stochastic modeling."
    ),
    "email": "pmpls13@gmail.com",
    "github": "https://github.com/pablolopse",
    "linkedin": "https://www.linkedin.com/in/pablolopse/",
    "cv_pdf": "cv.pdf",
}

PROJECTS = [
    {
        "slug": "lbo",
        "name": "Inditex LBO: Valuation, Debt Structure & Sponsor Returns",
        "repo": "https://github.com/pablolopse/inditex-lbo",
        "tags": ["Corporate Finance", "LBO", "Valuation", "Financial Modelling", "Excel"],
        "summary": (
            "An academic leveraged buyout of Inditex: entry valuation, a three-tranche senior "
            "debt structure with cash sweep and covenants, and sponsor returns under four growth "
            "scenarios. It asks whether a private equity fund could pay market price plus a "
            "premium and still reach a 20% IRR. Team project (3 people), MEFI. Hypothetical "
            "transaction, not affiliated with Inditex."
        ),
        "results": [
            "Entry at 18.1x EBITDA (EV of €203.7bn) with 4.0x senior leverage.",
            "Base case: 11.1% IRR and 1.69x MoM on a 2031 exit at 18x, well below the 20% target.",
            "Raising debt from 4.0x to 5.0x adds only 0.2 points of IRR in the base case; exiting at 16x cuts it to 8.3%.",
        ],
        "table": {
            "title": "Sponsor IRR at 4.0x senior leverage",
            "corner": "Revenue growth",
            "span": "Exit EV/EBITDA, 2031",
            "cols": ["15x", "16x", "18x", "20x"],
            "rows": [
                ("3%", ["1.7%", "3.2%", "6.0%", "8.6%"]),
                ("5%", ["4.2%", "5.8%", "8.6%", "11.1%"]),
                ("7% (base)", ["6.7%", "8.3%", "11.1%", "13.6%"]),
                ("10%, fading", ["9.9%", "11.5%", "14.3%", "16.9%"]),
            ],
            "base": (2, 2),
            "note": "Base case highlighted. No combination reaches the 20% target.",
        },
        "hero_img": "assets/img/projects/lbo_hero.png",
        "hero_caption": "Sponsor IRR by revenue growth and exit multiple.",
        "secondary_img": "assets/img/projects/lbo_secondary.png",
        "secondary_caption": "Sponsor IRR by debt structure, with interest deductibility capped at 30% of EBITDA.",
    },
    {
        "slug": "yieldcurve",
        "name": "Euro Area Yield Curve: PCA & Regime Detection",
        "repo": "https://github.com/pablolopse/euro-yield-curve-pca",
        "tags": ["Python", "scikit-learn", "Fixed Income", "PCA", "Clustering"],
        "summary": (
            "PCA of daily changes in the ECB's AAA euro area spot curve (11 maturities, 2004 to "
            "2026). K-means then splits the history into regimes, and an out-of-sample test checks "
            "whether knowing the regime helps to hedge a 10-year position. Team project (2 people), "
            "MEFI, extended afterwards."
        ),
        "results": [
            "Three factors (level, slope, curvature) explain 94.8% of the variance.",
            "Regimes break in February 2009, July 2014 and October 2022. Covid does not show up as one.",
            "Hedging with same-regime data removes 71.5% of the risk, less than the 76.0% obtained with the full history.",
        ],
        "hero_img": "assets/img/projects/yieldcurve_hero.png",
        "hero_caption": "Average curve in each regime found by k-means.",
        "secondary_img": "assets/img/projects/yieldcurve_secondary.png",
        "secondary_caption": "Loadings of the first three principal components, full sample.",
    },
    {
        "slug": "orderbook",
        "name": "Order Book Predictor — Neural Order Flow Forecasting",
        "repo": "https://github.com/pablolopse/orderbook_predictors",
        "tags": ["Python", "Keras/TensorFlow", "Market Microstructure"],
        "summary": (
            "A feed-forward neural network predicts short-term limit-order-book mid-price "
            "direction from multi-level bid/ask price-and-volume snapshots and recent order-flow "
            "history, benchmarked against linear and quadratic logistic regression baselines."
        ),
        "results": [
            "Regularized NN: 77.3% out-of-sample test accuracy (F1 76.4%) on a held-out 10,000-row set.",
            "Linear logistic regression baseline: 71.7% · Quadratic logistic regression: 73.4%",
            "Independently reproduced the original notebook's reported 0.7733 test accuracy (got 0.7734).",
        ],
        "hero_img": "assets/img/projects/orderbook_hero.png",
        "hero_caption": "Out-of-sample test accuracy across all five models.",
        "secondary_img": "assets/img/projects/orderbook_secondary.png",
        "secondary_caption": "NN training curves: an unstable run, an overfitting run, and the final dropout-regularized model.",
    },
    {
        "slug": "options",
        "name": "Options Pricer — Black-Scholes, Jump-Diffusion & Path-Dependent Models",
        "repo": "https://github.com/pablolopse/options_pricer",
        "tags": ["Python", "Monte Carlo", "PDE", "Variance Reduction", "Derivatives Pricing"],
        "summary": (
            "Prices European, American, and path-dependent (Asian) options seven ways — "
            "Black-Scholes and Merton jump-diffusion closed forms, a CRR binomial tree, an "
            "explicit finite-difference PDE solver, Longstaff-Schwartz Monte Carlo, and a "
            "variance-reduced Monte Carlo engine using antithetic variates — with analytic "
            "Greeks. The risk-free rate is pulled live from the 10-year Treasury yield."
        ),
        "results": [
            "Black-Scholes: 10.42 · American Binomial: 10.41 · American Finite-Difference: 10.41 · "
            "American LSM: 10.28 (spot=strike=100, T=1y, σ=0.20).",
            "Antithetic-variates variance reduction cuts Monte Carlo standard error by a "
            "consistent ~30% at matched path counts — equivalent to ~2x the paths for free.",
            "Arithmetic-average Asian call converges to ≈5.85, correctly below the vanilla "
            "European price of 10.43, reflecting the lower effective volatility of an averaged payoff.",
        ],
        "hero_img": "assets/img/projects/options_hero.png",
        "hero_caption": "Model comparison: Black-Scholes vs. jump-diffusion vs. binomial vs. PDE vs. LSM.",
        "secondary_img": "assets/img/projects/options_secondary.png",
        "secondary_caption": "Antithetic-variates Monte Carlo: ~30% lower standard error than plain Monte Carlo at every path count.",
    },
    {
        "slug": "skyrmion",
        "name": "Topological Charge and Skyrmion Writing under Realistic Excitations",
        "paper": "assets/papers/skyrmion_topological_charge.pdf",
        "tags": ["MuMax3", "Micromagnetics", "Stochastic Simulation", "Maximum Likelihood", "Statistical Physics"],
        "summary": (
            "Research paper for the GEFES award for students of the Spanish Royal Society of "
            "Physics (RSEF), supervised by Felipe García Sánchez. It simulates how a field pulse "
            "combined with a local anisotropy drop writes a skyrmion into a Pt/Co-like thin film, "
            "and measures how the energy barrier changes with the field."
        ),
        "results": [
            "Across 500 stochastic runs at 300 K, the write probability follows a constant-rate "
            "process and ln τ is linear in the field (R² = 0.993).",
            "The nucleation barrier falls at 300 meV/T between 100 and 400 mT. The same grid at "
            "T = 0 writes nothing.",
            "The absolute barrier depends on the simulation mesh. Its slope with the field shows no "
            "detectable dependence, although the test uses only two amplitudes.",
        ],
        "hero_img": "assets/img/projects/skyrmion_hero.png",
        "hero_caption": "Write probability against pulse length, and characteristic time against field.",
        "secondary_img": "assets/img/projects/skyrmion_secondary.png",
        "secondary_caption": "Writing at 400 mT and 300 K: initial state, last frame before the charge changes, and skyrmion.",
    },
    {
        "slug": "ising",
        "name": "Monte Carlo Simulation of the 2D Ising Model",
        "repo": "https://github.com/pablolopse/ising-model-simulation",
        "tags": ["Fortran", "Monte Carlo", "Statistical Physics"],
        "summary": (
            "A from-scratch Fortran implementation of three Monte Carlo algorithms "
            "(Metropolis, Glauber heat-bath, Wolff cluster) for the 2D Ising model, used to "
            "study critical slowing down, algorithmic ergodicity, and the ferromagnetic phase "
            "transition."
        ),
        "results": [
            "Finite-size scaling (Binder cumulant crossings) locates the critical temperature "
            "within ~0.15% of the exact Onsager solution (2.26919).",
            "Metropolis: Tc = 2.27259 · Glauber: Tc = 2.26932 · Wolff: Tc = 2.27196",
            "Heat capacity and susceptibility both sharpen near Tc as system size L grows — the "
            "correct finite-size signature of a continuous phase transition.",
        ],
        "hero_img": "assets/img/projects/ising_hero.png",
        "hero_caption": "Binder cumulant crossing used to extract the critical temperature.",
        "secondary_img": "assets/img/projects/ising_energy.png",
        "secondary_caption": "Energy per spin vs. temperature across system sizes.",
    },
    {
        "slug": "ljliquids",
        "name": "Lennard-Jones Fluid: g(r) via Monte Carlo & Liquid-State Theory",
        "repo": "https://github.com/pablo-05/LJLiquids",
        "tags": ["Fortran", "Monte Carlo", "Statistical Physics", "Liquid-State Theory"],
        "summary": (
            "Computed the radial distribution function g(r) of a Lennard-Jones fluid two "
            "independent ways — a 3D Metropolis Monte Carlo simulation and an iterative "
            "Ornstein-Zernike solution under Percus-Yevick and Hypernetted-Chain closures — "
            "across gas, near-critical, and liquid states, cross-validating theory against "
            "simulation. Collaborative project for an Advanced Statistical Physics course."
        ),
        "results": [
            "Gas state (ρ*=0.05, T*=0.95): both PY and HNC closures match Monte Carlo almost "
            "exactly (RMSE 0.017 and 0.029).",
            "Liquid state (ρ*=0.75, T*=0.95): both closures visibly overshoot the first "
            "coordination shell — a well-known, physically expected breakdown of integral-"
            "equation theory at high packing density, reproduced quantitatively (HNC RMSE "
            "0.075 vs PY 0.084).",
            "Full vs. cut-and-shifted potential g(r) curves overlap almost perfectly at the "
            "same state point, confirming truncation barely affects local structure.",
        ],
        "hero_img": "assets/img/projects/ljliquids_hero.png",
        "hero_caption": "Theory vs. Monte Carlo g(r) in the liquid regime — closures overshoot the first peak.",
        "secondary_img": "assets/img/projects/ljliquids_secondary.png",
        "secondary_caption": "Full vs. cut-and-shifted potential: near-identical g(r) at the same state point.",
    },
    {
        "slug": "nuclear",
        "name": "Nuclear Spectroscopy Lab",
        "repo": "https://github.com/pablolopse/nuclear-lab",
        "tags": ["Fortran", "Python", "Nuclear Physics"],
        "summary": (
            "Analysis code for two university nuclear-physics lab sessions: a Compton-scattering "
            "coincidence experiment and gamma-ray spectroscopy (NaI/HPGe detectors). A "
            "hand-written Fortran routine fits Gaussian peaks on multichannel-analyzer spectra by "
            "linearizing the fit with a log-parabola transform."
        ),
        "results": [
            "K-40 calibration peak (1460.8 keV): centroid 206.37 ch, FWHM 8.67 ch, area 88,664.8 "
            "counts — Fortran fit reproduced exactly.",
            "Background-subtracted Mg-4 spectrum peak fit: centroid 19.46 ch, FWHM 2.99 ch — "
            "matched exactly on independent re-run.",
        ],
        "hero_img": "assets/img/projects/nuclear_hero.png",
        "hero_caption": "Background-subtracted gamma spectrum of the Mg-4 sample.",
        "secondary_img": "assets/img/projects/nuclear_secondary.png",
        "secondary_caption": "Compton coincidence characterization spectrum (Co-60).",
    },
]

EDUCATION = [
    {
        "school": "Instituto BME, Madrid",
        "degree": "Master in Financial Engineering and Innovation",
        "period": "Sep 2026 – Expected Jun 2027",
        "details": [
            "Corporate Finance, Valuation, Debt Structuring, Financial Mathematics, Machine Learning.",
            "Core modules taught by industry practitioners.",
        ],
    },
    {
        "school": "University of Salamanca, Spain",
        "degree": "B.Sc. in Physics",
        "period": "Sep 2022 – Jul 2026",
        "details": [
            "Honours in Computational Physics and Statistical Physics.",
            "Coursework: Numerical Methods, Differential Equations, Statistical Physics, Quantum Mechanics.",
        ],
    },
    {
        "school": "Imperial College London",
        "degree": "Summer School in Machine Learning, Statistics, and Trading Systems",
        "period": "Jun 2025 – Jul 2025",
        "details": [
            "Selective programme integrating machine learning, stochastic processes, and quantitative modeling for financial markets.",
        ],
    },
]

EXPERIENCE = [
    {
        "role": "Interim Quant Analyst",
        "org": "Coral Homes / Lone Star Funds",
        "location": "Madrid, Spain",
        "period": "Jul 2025 – Sep 2025",
        "details": [
            "Analysed asset demand in a granular REO land portfolio, structuring every transaction since 2022.",
            "Built and compared forecasting models to support the disposal strategy, testing robustness and sensitivities.",
            "Presented results, methodology and model limitations to the team.",
        ],
    },
    {
        "role": "Freelance Software Developer",
        "org": "Independent Contractor",
        "location": "",
        "period": "Feb 2022 – Present",
        "details": [
            "Built automation, data-analytics pipelines, and backend infrastructure for clients in tech and finance.",
            "Designed scalable solutions using Python, SQL, and AWS; improved data processing throughput by 40%+.",
        ],
    },
    {
        "role": "Lead Software Engineer",
        "org": "ViralPlan",
        "location": "Barcelona, Spain",
        "period": "Feb 2023 – Jan 2024",
        "details": [
            "Led 3 engineers building internal tools that semi-automated content plans for client companies.",
            "Cut API latency by 35% by profiling and optimising production code.",
        ],
    },
    {
        "role": "Algorithmic Trading Developer",
        "org": "Smart Crypto",
        "location": "Barcelona, Spain",
        "period": "Oct 2022 – May 2023",
        "details": [
            "Developed a live algorithmic trading system for crypto futures on OKX.",
            "Synchronised orders across ~60 accounts so that fills were fair between accounts without moving the price.",
        ],
    },
    {
        "role": "Full Stack Engineer",
        "org": "BISITE Research Group, University of Salamanca",
        "location": "Salamanca, Spain",
        "period": "Sep 2020 – Jan 2022",
        "details": [
            "Built data pipelines and web applications for AI and IoT research projects.",
        ],
    },
]

AWARDS = [
    "RSEF – GEFES Research Awards for Undergraduate Students (2026)",
    "University of Salamanca Magna Cum Laude Young Talent Award, 2nd place in Sciences (2025)",
]

SKILLS = {
    "Finance": ["Financial statement analysis", "LBO modelling", "Debt structuring", "Valuation", "Yield curves", "Derivatives pricing"],
    "Programming & Tools": ["Excel", "Python (NumPy, Pandas, scikit-learn, TensorFlow/Keras)", "Fortran", "C++", "SQL", "Git", "AWS", "Docker"],
    "Quantitative Methods": ["Probability Theory", "Stochastic Calculus", "Monte Carlo Methods", "Optimization", "Time Series Analysis", "Game Theory"],
    "Languages": ["Spanish (Native)", "English (Full Professional)", "French (Elementary)", "Italian (Elementary)"],
}

INTERESTS = [
    "Volunteer and mentor through Pyfano, supporting children with cancer.",
    "Profitable poker player specializing in 3-max Hyper-Turbo (Spin & Go) formats.",
    "Chess player with a strong focus on game theory.",
    "Local darts league player, horse rider and breeder (Yeguada Alora).",
]
