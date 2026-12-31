# 🤖 DUM-E

**Digitally Unqualified Machine Entity**

> Artificial intelligence. Artificial confidence. Genuine embarrassment.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-orange?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Interface-FF4B4B?logo=streamlit&logoColor=white)
![Version](https://img.shields.io/badge/Version-1.0.0-success)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## 🚀 Live Demo

**[🤖 Meet DUM-E — Try the Live Application](https://the-dum-e.streamlit.app/)**

Go ahead. Say hello. Confuse it. Question its intelligence.

It probably won't help, but it'll be entertaining. 😂

---

DUM-E is a miniature experimental AI chatbot built to explore the fascinating world of machine learning, NLP and conversational systems.

Powered by traditional machine learning, a questionable personality, unpredictable chaos levels and an unnecessarily large ego, DUM-E attempts to understand human messages and respond accordingly.

It may not always understand what you're saying. It may not even understand what it's saying.

But at least it's confident.

---

## 🎯 Objective

Explore fundamental concepts of NLP, text classification, machine learning pipelines, session-based memory and conversational response generation through a deliberately ridiculous AI experiment.

## ⚙️ Features

- **Intent Classification:** Predicts user intent using TF-IDF and Logistic Regression.
- **Personality Engine:** Randomly switches between different personality states.
- **Chaos Engine:** Introduces unpredictable behaviour through randomly generated chaos levels.
- **Response Generation:** Generates responses based on predicted intent, personality and chaos.
- **Session Memory:** Maintains conversation history and temporary session information.
- **Unknown Intent Detection:** Uses confidence, similarity and vocabulary coverage heuristics to identify unfamiliar messages.
- **Interactive Interface:** A Streamlit-powered chat interface with a laboratory monitor.

## 🛠️ Technology Stack

| Technology          | Purpose                                    |
| ------------------- | ------------------------------------------ |
| Python 3.11         | Core programming language                  |
| Scikit-learn        | Intent classification and machine learning |
| TF-IDF              | Text feature extraction                    |
| Logistic Regression | Intent prediction                          |
| Pandas              | Data handling and exploration              |
| Streamlit           | Interactive chatbot interface              |
| Joblib              | Model serialization and loading            |
| JSON                | Intent dataset storage                     |

## 📂 Project Structure

```text
001-dum-e/
│
├── data/
│   └── intents.json
│
├── models/
│   └── intent_classifier.joblib
│
├── modules/
│   ├── __init__.py
│   ├── personality.py
│   ├── chaos.py
│   ├── response_generator.py
│   └── session_memory.py
│
├── tests/
│   ├── __init__.py
│   ├── test_personality.py
│   ├── test_chaos.py
│   ├── test_response_generator.py
│   └── test_session_memory.py
│
├── app.py
├── train.py
├── requirements.txt
├── README.md
└── stuff-and-things.ipynb
```

### 🗂️ Directory and File Responsibilities

| Component                    | Responsibility                                                                           |
| ---------------------------- | ---------------------------------------------------------------------------------------- |
| `data/`                    | Stores the dataset used to train DUM-E.                                                  |
| `intents.json`             | Contains intent labels, example patterns and response templates.                         |
| `models/`                  | Stores trained machine learning models.                                                  |
| `intent_classifier.joblib` | Contains the serialized TF-IDF and Logistic Regression pipeline.                         |
| `modules/`                 | Keeps individual chatbot components separate and reusable.                               |
| `personality.py`           | Handles DUM-E's personality states and behaviour styles.                                 |
| `chaos.py`                 | Generates chaos levels and their descriptions.                                           |
| `response_generator.py`    | Selects and modifies responses based on intent, personality and chaos.                   |
| `session_memory.py`        | Manages temporary conversation history and stored session information.                   |
| `tests/`                   | Contains individual scripts for manually testing the implemented modules.                |
| `app.py`                   | Runs the Streamlit chatbot interface and integrates all components.                      |
| `train.py`                 | Loads the intent dataset, trains the classifier and saves the model.                     |
| `requirements.txt`         | Lists dependencies specifically for Streamlit Community Cloud deployment.                |
| `README.md`                | Documents the experiment, architecture and usage instructions.                           |
| `stuff-and-things.ipynb`   | Documents concepts, implementation decisions, experiments, problems and lessons learned. |

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/silverbullet-ai/the-chaos-lab.git
cd the-chaos-lab/experiments/001-dum-e
```

### 2. Activate the Chaos Lab Environment

From the repository root:

```bash
conda activate chaos-env
```

DUM-E uses the shared Python environment maintained by The Chaos Lab.

### 3. Train the Model

```bash
python train.py
```

This generates the trained classifier inside the `models/` directory.

### 4. Launch DUM-E

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to start interacting with DUM-E.

## 🧪 Running Tests

Run the individual module tests from the DUM-E experiment directory:

```bash
python -m tests.test_personality
python -m tests.test_chaos
python -m tests.test_response_generator
python -m tests.test_session_memory
```

The `-m` flag executes the test modules in package context, allowing Python to resolve imports from the experiment directory correctly.

## 🌐 Live Deployment

DUM-E is deployed using Streamlit Community Cloud.

**Live Application:** [the-dum-e.streamlit.app](https://the-dum-e.streamlit.app/)

## 🚧 Known Limitations

- Intent classification is limited by the size and diversity of the training dataset.
- Unknown intent detection relies on heuristic thresholds and is not foolproof.
- Session memory does not provide genuine contextual understanding or persistent memory.
- Personality and chaos behaviours are random rather than learned.
- The model does not learn automatically from user conversations or feedback.
- Training accuracy does not establish how well the model generalizes to unseen messages.

## 🔮 Possible Future Improvements

DUM-E v1.0.0 is considered complete. Potential improvements may be explored in a future version:

- Expand the intent dataset.
- Introduce a proper evaluation dataset.
- Improve unknown-intent detection.
- Explore more sophisticated conversational context handling.
- Experiment with adaptive behaviour.

These are possibilities, not commitments. The experiment is allowed to remain ridiculous.

## 📌 Project Status

🟢 **Completed — v1.0.0**

Experiment 001 has successfully produced an artificially unintelligent chatbot.

The experiment is complete. Its intelligence remains questionable.

## ⚠️ Disclaimer

DUM-E believes it is a genius.

The developers make no such claims.

*Built with curiosity, questionable engineering decisions and absolutely no guarantee of intelligence.*

---

**Part of [The Chaos Lab](https://github.com/silverbullet-ai/the-chaos-lab)**

*Where curiosity meets questionable engineering decisions.*
