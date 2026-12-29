# Artificial Intelligence Applied to Industrial Control

This repository is part of a course designed to provide students with the fundamental concepts and techniques of Artificial Intelligence (AI) currently used to solve real-world problems in Industrial Control, taught at the University of the Basque Country (UPV/EHU).

Developed by [Artzai Picon](https://github.com/samtzai)

## Course order 2026/27 (Técnicas Avanzadas de IA)

| Practical | Where | Content |
|---|---|---|
| P1 | [`src/exercise_01`](./src/exercise_01/readme_exercise.md) | Learn a linear function |
| P2 | [`src/exercise_02`](./src/exercise_02/readme_exercise.md) | Learn a non-linear function |
| P3 | [`src/exercise_03`](./src/exercise_03/readme_exercise.md) | Learn a complex function |
| P4a | [`src/exercise_04`](./src/exercise_04/readme_exercise.md) | Steel defects (NEU): fully connected network vs CNN, with and without data augmentation |
| P4b | [`src/exercise_05`](./src/exercise_05/readme_exercise.md) | Steel defects (NEU): fine-tuning a pre-trained ResNet18 on the same split |
| P5 | [`src/exercise_06`](./src/exercise_06/readme_exercise.md) | ECG shockable vs non-shockable: fully connected and 1D CNN (part a), LSTM/GRU and CNN + RNN (part b) |
| P6 | [`notebooks/04_predictive_maintenance/02_unsupervised_anomaly`](./notebooks/04_predictive_maintenance/02_unsupervised_anomaly/) | Anomaly detection: notebooks n05 and n06 and their quizzes |
| Additional practical | [`src/exercise_11`](./src/exercise_11/readme_exercise.md) | Hieroglyph image classification. It was the course project (`src/project_2627`) in 2026/27 of the sister course "Aplicaciones de IA para Control Industrial" |
| Challenge (group) | [`challenge_2627`](./challenge_2627/README.md) | Tennessee Eastman process: fault detection and diagnosis, with an optional MCP + local LLM bonus |

Exercises 7 and 8 (autoencoders) and exercises 9 and 10 (CIFAR-10) are optional.

## What's included

This repository contains two main sections:

- **Notebooks** (`notebooks/`): Jupyter notebooks that help you understand the concepts taught in class.
- **Source code** (`src/`): modular Python code, closer to professional practice than notebooks.

### Notebooks (`notebooks/`)

Every notebook is listed the same way: the notebook file, its quiz when there is one, and a Colab badge.

- **n00** has no quiz.
- Both PCA notebooks (**n08**) share one quiz.
- **n12**, **n13** and **n14** share one quiz (the file is named after n14). **n15** has its own quiz.

#### Environment setup (`00_python_basics/`)

| Id | Notebook | Quiz | Colab |
|---|---|---|---|
| n00 | [Python basics](./notebooks/00_python_basics/n00_python_basics_introduction.ipynb) | — | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/00_python_basics/n00_python_basics_introduction.ipynb) |

#### Introduction to AI (`01_introduction/`)

| Id | Notebook | Quiz | Colab |
|---|---|---|---|
| n01 | [Linear model training](./notebooks/01_introduction/n01_linear_model_training.ipynb) | [quiz](./notebooks/01_introduction/n01_linear_model_training_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/01_introduction/n01_linear_model_training.ipynb) |
| n02 | [Complex function fitting](./notebooks/01_introduction/n02_complex_function_fitting.ipynb) | [quiz](./notebooks/01_introduction/n02_complex_function_fitting_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/01_introduction/n02_complex_function_fitting.ipynb) |

#### Predictive maintenance (`04_predictive_maintenance/`)

| Id | Notebook | Quiz | Colab |
|---|---|---|---|
| n03 | [Classification tutorial](./notebooks/04_predictive_maintenance/01_supervised_classification/n03_classification_tutorial.ipynb) | [quiz](./notebooks/04_predictive_maintenance/01_supervised_classification/n03_classification_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/01_supervised_classification/n03_classification_tutorial.ipynb) |
| n03b | [AI4I 2020 machine failure classification](./notebooks/04_predictive_maintenance/01_supervised_classification/n03b_ai4i_failure_classification.ipynb) | [quiz](./notebooks/04_predictive_maintenance/01_supervised_classification/n03b_ai4i_failure_classification_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/01_supervised_classification/n03b_ai4i_failure_classification.ipynb) |
| n04 | [K-means clustering](./notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n04_kmeans_clustering_tutorial.ipynb) | [quiz](./notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n04_kmeans_clustering_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n04_kmeans_clustering_tutorial.ipynb) |
| n05 | [Simple 2D anomaly detection](./notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n05_simple_2d_anomaly_detection.ipynb) | [quiz](./notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n05_simple_2d_anomaly_det_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n05_simple_2d_anomaly_detection.ipynb) |
| n06 | [Anomaly detection](./notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n06_anomaly_detection_tutorial.ipynb) | [quiz](./notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n06_anomaly_detection_tutorial_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/02_unsupervised_anomaly/n06_anomaly_detection_tutorial.ipynb) |
| n07 | [Overfitting and underfitting](./notebooks/04_predictive_maintenance/03_overfitting/n07_overfitting_underfitting_demo_sin.ipynb) | [quiz](./notebooks/04_predictive_maintenance/03_overfitting/n07_overfitting_evaluation_questionnaire.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/03_overfitting/n07_overfitting_underfitting_demo_sin.ipynb) |
| n08 | [PCA in 2D](./notebooks/04_predictive_maintenance/04_feature_selection/n08_pca_2d_demonstration.ipynb) | [quiz](./notebooks/04_predictive_maintenance/04_feature_selection/n08_pca_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/04_feature_selection/n08_pca_2d_demonstration.ipynb) |
| n08 | [PCA demonstration](./notebooks/04_predictive_maintenance/04_feature_selection/n08_pca_demonstration.ipynb) | [quiz](./notebooks/04_predictive_maintenance/04_feature_selection/n08_pca_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/04_feature_selection/n08_pca_demonstration.ipynb) |
| n09 | [Synthetic wine quality classification](./notebooks/04_predictive_maintenance/05_supervised_classification_app/n09_wine_quality_clf.ipynb) | [quiz](./notebooks/04_predictive_maintenance/05_supervised_classification_app/n09_wine_quality_clf_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/05_supervised_classification_app/n09_wine_quality_clf.ipynb) |
| n10 | [Synthetic wine quality regression](./notebooks/04_predictive_maintenance/05_supervised_classification_app/n10_wine_quality_reg.ipynb) | [quiz](./notebooks/04_predictive_maintenance/05_supervised_classification_app/n10_wine_quality_reg_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/05_supervised_classification_app/n10_wine_quality_reg.ipynb) |
| n11 | [NASA C-MAPSS remaining useful life prediction](./notebooks/04_predictive_maintenance/06_remaining_useful_life/n11_cmapss_rul_prediction.ipynb) | [quiz](./notebooks/04_predictive_maintenance/06_remaining_useful_life/n11_cmapss_rul_prediction_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/04_predictive_maintenance/06_remaining_useful_life/n11_cmapss_rul_prediction.ipynb) |

#### Steel defects classification (`06_steel_defects_classification/`), tutorial for P4a and P4b

| Id | Notebook | Quiz | Colab |
|---|---|---|---|
| n12 | [NEU binary classification](./notebooks/06_steel_defects_classification/n12_steel_defect_neu_binary.ipynb) | [quiz](./notebooks/06_steel_defects_classification/n14_steel_defect_data_augmentation_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/06_steel_defects_classification/n12_steel_defect_neu_binary.ipynb) |
| n13 | [NEU multiclass classification](./notebooks/06_steel_defects_classification/n13_steel_defect_neu_multiclass.ipynb) | [quiz](./notebooks/06_steel_defects_classification/n14_steel_defect_data_augmentation_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/06_steel_defects_classification/n13_steel_defect_neu_multiclass.ipynb) |
| n14 | [NEU data augmentation](./notebooks/06_steel_defects_classification/n14_steel_defect_neu_multiclass_augmentation.ipynb) | [quiz](./notebooks/06_steel_defects_classification/n14_steel_defect_data_augmentation_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/06_steel_defects_classification/n14_steel_defect_neu_multiclass_augmentation.ipynb) |
| n15 | [NEU ResNet18 transfer learning and fine-tuning](./notebooks/06_steel_defects_classification/n15_steel_defect_neu_finetuning_resnet18.ipynb) | [quiz](./notebooks/06_steel_defects_classification/n15_steel_defect_neu_finetuning_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/06_steel_defects_classification/n15_steel_defect_neu_finetuning_resnet18.ipynb) |

#### Reinforcement learning (`06_reinforcement_learning/`)

| Id | Notebook | Quiz | Colab |
|---|---|---|---|
| n16 | [Grid robot Q-learning](./notebooks/06_reinforcement_learning/n16_grid_robot_qlearning_tutorial_training_process.ipynb) | [quiz](./notebooks/06_reinforcement_learning/n16_grid_robot_qlearning_tutorial_training_process_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/06_reinforcement_learning/n16_grid_robot_qlearning_tutorial_training_process.ipynb) |
| n17 | [Lunar Lander deep Q-learning (DQN)](./notebooks/06_reinforcement_learning/n17_lunar_lander_reinforcement_learning.ipynb) | [quiz](./notebooks/06_reinforcement_learning/n17_lunar_lander_reinforcement_learning_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/06_reinforcement_learning/n17_lunar_lander_reinforcement_learning.ipynb) |
| n18 | [Cart-pole: RL (DQN) vs. classical control (PID, LQR)](./notebooks/06_reinforcement_learning/n18_cartpole_rl_vs_control.ipynb) | [quiz](./notebooks/06_reinforcement_learning/n18_cartpole_rl_vs_control_quiz.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/notebooks/06_reinforcement_learning/n18_cartpole_rl_vs_control.ipynb) |

### Source code (`src/`)

- [Exercise 1](./src/exercise_01/readme_exercise.md): Learn a linear function with PyTorch (P1)
- [Exercise 2](./src/exercise_02/readme_exercise.md): Learn a non-linear function with PyTorch (P2)
- [Exercise 3](./src/exercise_03/readme_exercise.md): Learn a complex function with PyTorch (P3)
- [Exercise 4](./src/exercise_04/readme_exercise.md): Steel surface defect classification on NEU (fully connected network vs CNN, with and without data augmentation) (P4a)
- [Exercise 5](./src/exercise_05/readme_exercise.md): Fine-tuning a pre-trained ResNet18 on NEU steel defects (P4b)
- [Exercise 6](./src/exercise_06/readme_exercise.md): Defibrillation detection from ECG (part a: fully connected and 1D CNN; part b: LSTM/GRU and CNN + RNN) (P5)
- [Exercise 7](./src/exercise_07/readme_exercise.md): Convolutional autoencoder on CIFAR-10 (optional)
- [Exercise 8](./src/exercise_08/readme_exercise.md): Variational autoencoder on CIFAR-10 (optional)
- [Exercise 9](./src/exercise_09/readme_exercise.md): Image classification on CIFAR-10 (fully connected; baseline for exercise 10) (optional extra)
- [Exercise 10](./src/exercise_10/readme_exercise.md): Image classification on CIFAR-10 (CNN, with and without data augmentation) (optional extra)
- Utilities (`utils/`): [`prepare_ecg_data.py`](./src/utils/prepare_ecg_data.py) joins and extracts the ECG dataset.
- [Exercise 11](./src/exercise_11/readme_exercise.md): Hieroglyph image classification (formerly the course project `src/project_2627` of "Aplicaciones de IA para Control Industrial", 2026/27).
- Exercise outputs go in `outs/exercise_XX/` (not `out/`). Submit each exercise as a zip containing `src/` and `outs/`, with the report in Markdown (`.md`, not PDF).

### Data (`data/`)

- ECG datasets for biomedical signal processing.
- Exercise 6 automatically joins the two ECG zip fragments and extracts `data/ecg/cut_pub_4sec.mat` on first use. Alternatively, run `python -m src.utils.prepare_ecg_data` from the repository root. In Colab, clone the repository first, change to its root with `%cd`, and run `!python -m src.utils.prepare_ecg_data`. Existing extracted data is reused; allow disk space for the archive and extracted file.
- NEU Surface Defect Database (steel defects) for exercises 4 and 5. It is downloaded automatically into `data/neu/` (ignored by git) the first time you run `uv run python -m src.exercise_04.dataset` or `uv run python -m src.exercise_05.dataset`.

### Configuration files

- `pyproject.toml`: Python project configuration.
- `Makefile`: build and automation scripts (Linux/macOS).
- `make.bat`: Windows equivalent of the Makefile.

## Run in Google Colab

Use the Colab badge in the notebook tables above. Complete and submit the quizzes (`.md`) as you would when working locally.

## Installation
Follow this section if you are installing the development tools in your own computer.
This process has been already done at the University lab.
In that case, go to the "Open the repository in VS Code" section.

On Linux, you can use the [Makefile](./Makefile) to create the environment.

### Install applications
<!-- 1) Install python3 from the Microsoft Store (python 3.13) -->
#### macOS
1) Install [Visual Studio Code for macOS](https://code.visualstudio.com/download).
2) Install Git by opening Terminal and running:
   ```bash
   xcode-select --install
   ```
   Follow the prompt to install the Xcode Command Line Tools; this provides Git.
3) Install the `uv` Python package manager in Terminal:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```
   Close and reopen Terminal so `uv` is available on your `PATH`.
4) Install a compatible Python version:
   ```bash
   uv python install 3.13
   ```

#### Linux
Install `uv` from Terminal:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### Windows
1) Install Visual Studio Code and Git for Windows.
2) Install `uv` in PowerShell:
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```
   Restart the terminal, or add `uv` to the current session's path:
   ```powershell
   $env:Path += ";$env:USERPROFILE\.local\bin"
   ```

### Configure Windows policies

On Windows, if long paths are not enabled, enable them in PowerShell with admin rights:

1) Open PowerShell with Administrative privileges (**Run as administrator**)
2) Execute the following command to allow long paths:
```bash
New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
```
3) Execute the following command in administrative rights powershell to allow script execution (**Run as administrator**)

Note: In windows, if script running rights are not allowed, change script policy in Powershell with admin rights for your user.

```bash
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```
## Configure your development stack
1) Open VSCode
2) Install the following extensions on the extensions tab in VS Code
    - Recommended extensions in VS Code:
        - Jupyter
        <!-- - WSL -->
        <!-- - Remote Explorer -->
        - Python
        <!-- - Excel Viewer -->
        - Git Graph
        - Rainbow CSV
        <!-- - Ruff -->
        <!-- - vscode-pydata-viewer -->
        - Markdown Preview Mermaid Support
        <!-- - Remote SSH -->
        <!-- - Material Icon Theme -->
3) Configure git
    - In VSCode, open new terminal (menu, terminal, new)
    - Run the following commands:
        Configure name and email in git
        ```bash
        git config --global user.name "Your Name"
        git config --global user.email "Your Email"
        ```
        Set merge (instead of rebase) as the default strategy for `git pull`
        ```bash
        git config --global pull.rebase false
        git config --global pull.ff false
        ```
    - Alternatively, run the `git-config` target from the [Makefile](./Makefile) (Linux/macOS) or [make.bat](./make.bat) (Windows):
        ```bash
        make git-config GIT_NAME="Your Name" GIT_EMAIL="your@email.com"
        make.bat git-config "Your Name" "your@email.com"
        ```
    - Close the terminal

## Open the repository in VS Code
1) Open VS Code
2) OPTION1: Clone the repository from github (if not downloaded from eGela)
    - Open the command palette (Ctrl+Shift+P)
    - Write "Git: Clone"
    - select "clone from github". This will help you clone the repository without the need of ssh keys
    - Write the url of the repository: https://github.com/samtzai/course_ai_for_industrial_control_students
    - Select the folder where you want to clone the repository
3) OPTION2: If you downloaded the ZIP from GitHub:
    - Go to code in github and select download zip
    - Unzip the folder
    - Move the unzipped folder to a short path (e.g. C:\practicas_ia)
4) Open the repository
    - Open the command palette (Ctrl+Shift+P)
    - Write "File: Open Folder..."
    - Select the folder where you cloned the repository

## Create environment
1) Open your project in VS Code
2) Open a new Terminal in vscode (tools->terminal-> new)
    - Execute uv to install environment
        ```bash
        uv sync
        ```
    - Make sure that the environment is activated:
        - Linux/macOS:
        ```bash
        source .venv/bin/activate
        ```
        - Windows (PowerShell):
        ```bash
        .\.venv\Scripts\Activate.ps1
        ```

  <!-- In windows, If you have permissions issues to run the command execute bypassing the execution permits:

  ```bash
    Powershell -ExecutionPolicy Bypass -File ".\scripts\create_env.ps1"
  ```
  Or allow script running the following command in a administrative rights powershell:
  ```bash
    Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
  ``` -->


  When VS Code detects that you are creating a new environment, say yes

## Run/Debug a Jupyter notebook in VS Code
0) Open the notebook you want to run and make sure it is on the active tab.
1) Press "Run All" to run the whole notebook
![Selecting environment](./assets/select_env.png)
2) Select the generated environment (.venv)

If we want to debug step by step instead, we will go to the cell:
1) press "Run-By-Line":
2) press "run next line"
![Debugging Cell](./assets/cell_debug.png)
Remember that you can set breakpoints (red-dots). Code execution will stop there.

## Run/Debug a module in VS Code
1) Open the repository in VS Code
2) Open the "run and debug" section
3) Select the configuration you want to run (e.g. "Python: Module" or "exercise_01.dataset")
4) Press Start debugging

<!-- ## Submitting the code
When you finish the exercise, you need to submit the code to the course coordinator.
1) Submit the code to the course coordinator by pushing the changes to your repository
```bash
git add .
git commit -m "commit message"
git push
``` -->

