import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

data = [
    ("Central bank raises interest rates amid inflation concerns", "Business"),
    ("Stock markets rally following strong quarterly corporate earnings", "Business"),
    ("Tech giant unveils new AI chip for cloud data centers", "Technology"),
    ("New smartphone features faster processor and improved battery life", "Technology"),
    ("National cricket team wins series finale in thrilling chase", "Sports"),
    ("Star football striker scores hat trick in championship match", "Sports"),
    ("Parliament passes new renewable energy infrastructure bill", "Politics"),
    ("Prime minister meets foreign leaders at international climate summit", "Politics"),
    ("Prince of Pop Justin Bieber announces new world tour across USA and Europe", "Entertainment"),
    ("Grammy winning singer releases new pop album topping global music charts", "Entertainment"),
]

texts, labels = zip(*data)
model = make_pipeline(TfidfVectorizer(stop_words="english"), MultinomialNB())
model.fit(texts, labels)
joblib.dump(model, "news_classifier.joblib")
print("Model trained!")
