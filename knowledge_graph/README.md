# Knowledge Graph from Text

This project is a Streamlit web application that generates a knowledge graph from a given text. You can either upload a text file or input the text directly. The application then processes the text, extracts entities and relationships, and visualizes them as a knowledge graph.

## Demo

![Knowledge Graph GIF](https://iconscout.com/icon/knowledge-graph-4)

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How it Works](#how-it-works)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)
- [Acknowledgments](#acknowledgments)

## Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.13 or higher
- Pip for package installation

You will also need an OpenAI API key to use the language model for graph generation.

## Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/knowledge-graph.git
    cd knowledge-graph
    ```

2.  **Create a virtual environment:**

    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**

    Create a `.env` file in the root of the project and add your OpenAI API key:

    ```
    OPENAI_API_KEY="your-openai-api-key"
    ```

## Usage

To run the Streamlit application, use the following command:

```bash
streamlit run app.py
```

This will open the application in your web browser. You can then choose to either upload a `.txt` file or paste text into the text area. After providing the text, click on "Generate Knowledge Graph" to see the visualization.

## Project Structure

```
.
├── app.py
├── generate_knowledge_graph.py
├── main.py
├── requirements.txt
├── .env
├── .gitignore
├── pyproject.toml
└── README.md
```

-   `app.py`: The main Streamlit application file.
-   `generate_knowledge_graph.py`: Contains the logic for generating the knowledge graph.
-   `main.py`: The main entry point of the project.
-   `requirements.txt`: A list of all the project dependencies.
-   `.env`: The file where you can store your secret keys.
-   `.gitignore`: Files and directories to be ignored by git.
-   `pyproject.toml`: This file contains build system requirements and information, which are used by pip to build the package.
-   `README.md`: This file.

## How it Works

The application uses the following libraries:

-   **Streamlit:** For creating the web interface.
-   **LangChain:** For processing the text and extracting the graph data using an LLM.
-   **OpenAI:** To provide the language model for `LangChain`.
-   **Pyvis:** For visualizing the knowledge graph.

The process is as follows:

1.  The user provides text through the Streamlit interface.
2.  The text is passed to a `LLMGraphTransformer` from `langchain_experimental` which uses an OpenAI model to convert the text into graph documents.
3.  The graph documents, containing nodes and relationships, are then visualized using `Pyvis`.
4.  The resulting graph is displayed in the Streamlit application.

## Technologies Used

-   [Python](https://www.python.org/)
-   [Streamlit](https://streamlit.io/)
-   [LangChain](https://www.langchain.com/)
-   [OpenAI](https://openai.com/)
-   [Pyvis](https://pyvis.readthedocs.io/en/latest/)

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue if you have any suggestions or find any bugs.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

[Your Name]

## Acknowledgments

- [Streamlit](https://streamlit.io/)
- [LangChain](https://www.langchain.com/)
- [OpenAI](https://openai.com/)
- [Pyvis](https://pyvis.readthedocs.io/en/latest/)