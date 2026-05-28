valid_topics = {

    "python": [
        "variables",
        "data types",
        "operators",
        "if else",
        "loops",
        "functions",
        "lists",
        "tuples",
        "dictionary",
        "sets",
        "oops",
        "file handling",
        "exception handling"
    ],

    "c": [
        "variables",
        "data types",
        "operators",
        "if else",
        "loops",
        "functions",
        "arrays",
        "strings",
        "pointers",
        "structures",
        "file handling"
    ],

    "data science": [
        "numpy",
        "pandas",
        "statistics",
        "data visualization",
        "data cleaning",
        "machine learning",
        "feature engineering"
    ],

    "ai": [
        "machine learning",
        "deep learning",
        "neural networks",
        "nlp",
        "computer vision",
        "generative ai"
    ],

    "ml": [
        "supervised learning",
        "unsupervised learning",
        "regression",
        "classification",
        "clustering",
        "decision tree",
        "random forest"
    ]
}


def validate_topic(topic, subtopic):

    topic = topic.lower().strip()
    subtopic = subtopic.lower().strip()

    if topic in valid_topics:

        if subtopic in valid_topics[topic]:
            return True

    return False