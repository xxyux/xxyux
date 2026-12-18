## Hi there 👋 I'm Xiangrui Yu

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&size=16&pause=1000&vCenter=true&width=520&height=24&lines=Making+large-scale+pretraining+faster;Optimizers+%C3%97+Attention+%C3%97+Distributed+Training;It+is+what+it+is+-+let's+eat+first+%F0%9F%8D%9A)](https://git.io/typing-svg)

![followers](https://img.shields.io/github/followers/xxyux?logo=GitHub&style=flat-square)
![stars](https://img.shields.io/github/stars/xxyux?logo=GitHub&style=flat-square)
[![Google Scholar](https://img.shields.io/badge/Google%20Scholar-4285F4?style=flat-square&logo=googlescholar&logoColor=white)](https://scholar.google.com/citations?user=8XNC1E0AAAAJ&hl=en)
[![Gmail](https://img.shields.io/badge/yxr010527%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:yxr010527@gmail.com)

## About me 📝

🏢 <i>Pretraining infra engineer at <b>Baidu BMU</b> and <b>owner of the optimizer infra for ERNIE</b>.</i><br>
⚙️ <i>Build <b>distributed optimizers</b>, from Muon updates to per-group optimizer composition, sharded state, and checkpointing.</i><br>
🎯 <i>Work on <b>attention kernels and training reproducibility</b>, including deterministic backward passes for FlashAttention and FlashMask.</i><br>
🔍 <i>Enjoy tracking down where training time and memory go, from GPU kernels and host synchronization to distributed communication.</i><br>
🍚 <i>Life motto: <b>事已至此，先吃饭吧</b> — it is what it is, let's eat first.</i>

## Featured Work ✨

- 🧩 **[MixedOptimizer](https://github.com/PaddlePaddle/Paddle/pull/79844)** — lets one distributed training run use different optimizers and hyperparameters for different parameter groups. In Paddle, `MixedShardingOptimizer` keeps matrices whole when their update rules require it and shards other tensors element-wise.
- 🎯 **Deterministic FlashAttention & FlashMask** — added [deterministic backward kernels](https://github.com/PaddlePaddle/flash-attention/pull/93) and [Paddle integration](https://github.com/PaddlePaddle/Paddle/pull/76496) for v3, then [made empty-tile skipping work with deterministic scheduling](https://github.com/PaddlePaddle/flash-attention/pull/144).
- ⚡ **[Muon with distributed sharding](https://github.com/PaddlePaddle/Paddle/pull/78335)** — brought Newton–Schulz orthogonalized updates to Paddle and kept them local by assigning whole matrices to owner ranks. Also worked on [batched Newton–Schulz](https://github.com/PaddlePaddle/Paddle/pull/79482) and [symmetric GEMM](https://github.com/PaddlePaddle/Paddle/pull/79694) for Muon updates.
- 📐 **[Memory-efficient variable-length attention](https://github.com/PaddlePaddle/Paddle/pull/76886)** — removed padding from the log-sum-exp buffer in FlashAttention and FlashMask v2, so it scales with the actual number of tokens rather than the longest sequence in the batch.
- 🔀 **[Model-aware Muon sharding](https://github.com/PaddlePaddle/Paddle/pull/78716)** — let frameworks define how Muon splits QKV and FFN weights for updates, and let the sharding optimizer discover communication groups from parameter metadata instead of hard-coding dense and MoE paths.

## Experience 💼

- 🏢 <b>Baidu</b>, BMU Pretraining Infra — Optimizer Infra Owner for ERNIE · <i>2025 – Present</i>

## Education 🎓

- 🎓 <b>The Hong Kong University of Science and Technology (Guangzhou)</b> — MPhil, Data Science and Analytics (DSA) Thrust · <i>2023 – 2025</i>
- 🎓 <b>China University of Petroleum, Beijing</b> — B.Eng. in Computer Science and Technology · <i>2019 – 2023</i>

## Organizations 🤝

- 🔬 **[HPMLL](https://github.com/HPMLL)** — High Performance Machine Learning Laboratory, HKUST (Guangzhou)
- 🐋 **[PaddlePaddle](https://github.com/PaddlePaddle)** — Open-source deep learning framework

## Languages and Tools 🛠️

![Python](https://img.shields.io/badge/Python-14354C.svg?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C.svg?style=flat-square&logo=c%2B%2B&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA-76B900.svg?style=flat-square&logo=nvidia&logoColor=white)
![PaddlePaddle](https://img.shields.io/badge/PaddlePaddle-0062B0.svg?style=flat-square&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)

## GitHub Stats 📊

<p align="left">
  <img src="https://github-readme-stats.vercel.app/api?username=xxyux&show_icons=true&theme=tokyonight&hide_border=true" alt="xxyux's GitHub stats" height="165"/>
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=xxyux&layout=compact&langs_count=6&theme=tokyonight&hide_border=true" alt="Top languages" height="165"/>
</p>

<a href="https://github.com/xxyux/xxyux/blob/main/assets/contributions.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/contributions-dark.svg">
    <img src="./assets/contributions-light.svg" alt="My contributions by language: lines added in public commits, including forks and upstream pull requests. Open the full table and methodology." width="720">
  </picture>
</a>

<p align="left">
  <img src="https://streak-stats.demolab.com?user=xxyux&theme=tokyonight&hide_border=true" alt="GitHub streak" width="55%"/>
</p>
