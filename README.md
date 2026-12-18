<a href="https://www.ethanjoule.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/banner-dark.svg">
    <img alt="Ethan Joule, machine learning engineer, Johannesburg and Cape Town. Focused on LLM and retrieval systems, with a background in reinforcement learning, recommender systems and probabilistic models. Open to ML engineering roles." src="assets/rosepine/banner-light.svg" width="100%">
  </picture>
</a>

<p align="center">
  <a href="https://www.ethanjoule.com"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-ethanjoule.com-eb6f92?style=flat-square&labelColor=232136"></a>
  <a href="https://www.linkedin.com/in/ethan-joule-ab2b71194/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-ethan--joule-c4a7e7?style=flat-square&labelColor=232136"></a>
  <a href="mailto:ethanjohnjoule@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-get_in_touch-f6c177?style=flat-square&labelColor=232136"></a>
  <a href="https://www.ethanjoule.com/EthanJoule_CV.pdf"><img alt="CV" src="https://img.shields.io/badge/CV-PDF-9ccfd8?style=flat-square&labelColor=232136"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/heading-projects-dark.svg">
  <img alt="Projects" src="assets/rosepine/heading-projects-light.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://www.ethanjoule.com/f1tenth.html">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/card-f1tenth-dark.gif">
          <img alt="Replay of one final-evaluation episode on Yas Marina: TD3 and Follow-the-Gap start together; Follow-the-Gap slows for the hairpin, TD3 arrives too fast and crashes" src="assets/rosepine/card-f1tenth-light.gif" width="100%">
        </picture>
      </a>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/card-f1tenth-header-dark.svg">
        <img alt="Autonomous Racing with Deep RL. Plus 1.7% faster on familiar tracks; 12 to 28% of laps finished on Yas Marina. PyTorch, Stable-Baselines3, Gymnasium." src="assets/rosepine/card-f1tenth-header-light.svg" width="100%">
      </picture>
      My final-year engineering project: TD3 and SAC agents race a simulated F1TENTH car, a 1:10-scale autonomous race car, from LiDAR alone, against tuned classical controllers on four tracks they never trained on. Fast where the corners look familiar; the classical controller won overall.
      <br><br>
      <a href="https://www.ethanjoule.com/f1tenth.html">Case study</a> ·
      <a href="https://github.com/doodoobird189/F1Tenth">Code</a>
    </td>
    <td width="50%" valign="top">
      <a href="https://www.ethanjoule.com/recommender.html">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/card-recommender-dark.jpg">
          <img alt="The recommender app showing film recommendations, each explained by films the user liked" src="assets/rosepine/card-recommender-light.jpg" width="100%">
        </picture>
      </a>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/card-recommender-header-dark.svg">
        <img alt="Hybrid Movie Recommender. Plus 11% NDCG at 10 and plus 29% Recall at 10 over ALS alone. NumPy, SciPy, Flask, Docker, CI." src="assets/rosepine/card-recommender-header-light.svg" width="100%">
      </picture>
      Implicit ALS blended with the MovieLens tag genome, trained on 32 million ratings, with an explanation for every pick and instant recommendations for brand-new visitors.
      <br><br>
      <a href="https://doodoobird189-movie-recommender.hf.space">Live demo</a> ·
      <a href="https://www.ethanjoule.com/recommender.html">Case study</a> ·
      <a href="https://github.com/doodoobird189/recommender">Code</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://www.ethanjoule.com/wumpus.html">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/card-wumpus-dark.gif">
          <img alt="Animation of the tracker following a hidden wumpus through a grid full of false-alarm detections" src="assets/rosepine/card-wumpus-light.gif" width="100%">
        </picture>
      </a>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/card-wumpus-header-dark.svg">
        <img alt="Find the Wumpus. 94% of 200 steps tracked exactly; under 0.25 cells mean error with smoothing. C++, Python, HMMs, belief propagation, EM." src="assets/rosepine/card-wumpus-header-light.svg" width="100%">
      </picture>
      Tracks a creature that is never seen directly, through a grid full of false alarms, with a Hidden Markov Model, junction-tree inference and EM for the unknown sensor parameters.
      <br><br>
      <a href="https://www.ethanjoule.com/wumpus.html">Case study</a> ·
      <a href="https://www.ethanjoule.com/assets/wumpus/EthanJoule_Wumpus_Report.pdf">Report</a> ·
      <a href="https://github.com/doodoobird189/wumpus-tracker">Code</a>
    </td>
    <td width="50%" valign="top">
      <a href="https://www.ethanjoule.com/research-agent.html">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/card-research-dark.svg">
          <img alt="Pipeline diagram: planner, parallel researchers, a link check in code, fact checker and report writer" src="assets/rosepine/card-research-light.svg" width="100%">
        </picture>
      </a>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/card-research-header-dark.svg">
        <img alt="Multi-Agent Research Assistant. 14 to 19 findings per question, up from 4 to 5; 106 sources consulted by the fact checker. CrewAI, OpenAI, Pydantic." src="assets/rosepine/card-research-header-light.svg" width="100%">
      </picture>
      A CrewAI pipeline that plans, researches in parallel, fact-checks every claim and writes a cited report. Fabricated sources are caught in code, not by another LLM.
      <br><br>
      <a href="https://www.ethanjoule.com/research-agent.html">Case study</a> ·
      <a href="https://github.com/doodoobird189/research-agent">Code</a>
    </td>
  </tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/toolkit-dark.svg">
  <img alt="Toolkit. Machine learning: PyTorch, TensorFlow, scikit-learn, Stable-Baselines3, Gymnasium. LLMs and agents: OpenAI API, RAG, LLM evaluation, CrewAI, Qdrant. Backend and data: Python, FastAPI, Pydantic, PostgreSQL, Pandas, NumPy. Shipping: Docker, GitHub Actions, pytest, Linux, GCP, Hugging Face. Also: SQL, C/C++, C#, TypeScript, R." src="assets/rosepine/toolkit-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/heading-interests-dark.svg">
  <img alt="Interests" src="assets/rosepine/heading-interests-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/interests-dark.svg">
  <img alt="Interests. At the desk: reinforcement learning, recommender systems, probabilistic models, LLM agents. Off the clock: chess, soccer, movies, anime, sci-fi, fantasy, and supporting Liverpool." src="assets/rosepine/interests-light.svg" width="100%">
</picture>

<br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rosepine/footer-dark.svg">
  <img alt="" src="assets/rosepine/footer-light.svg" width="100%">
</picture>
