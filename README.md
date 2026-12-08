# SMS Spam Detector

I trained a Python program to spot spam in text messages. I built an app where you can paste a message and see whether the program thinks it is spam and how sure it is.

[Open the live SMS Spam Detector](https://agimama-sms-spam-detector.streamlit.app/)

## Run the app on your computer

Use Python 3.12. Open a terminal in the project folder. Run this command to give the project its own space for Python packages.

```bash
python -m venv .venv
```

On macOS or Linux, turn it on with this command.

```bash
source .venv/bin/activate
```

In Windows PowerShell, turn it on with this command.

```powershell
.venv\Scripts\Activate.ps1
```

Install the packages and start the app.

```bash
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Type or paste a text message and select **Check message**. The app shows **Spam** or **Not spam**. The percentage is how sure the program is about that answer. If it finds nothing it can use to make a guess, it asks you to try another message. The app uses the saved model in `sms_spam_model.joblib`, so you can start it without downloading the training data or training the model again.

## Train the model again

From the project folder, run these commands to install the notebook packages and run every step in the notebook.

```bash
python -m pip install -r requirements-notebook.txt
python -m nbconvert --to notebook --execute --inplace sms_spam_detector.ipynb
```

If you already use Jupyter, open `sms_spam_detector.ipynb`, select the Python environment you set up above, and run all the cells. The notebook checks the data, compares two models, and saves the better one for the app. It downloads a new copy of the data if the file in `data/` is missing or damaged. The notebook and app share the text-cleaning code in `sms_preprocessing.py`.

## Where the messages came from

Almeida, T. & Hidalgo, J. (2011). *SMS Spam Collection* [Dataset]. UCI Machine Learning Repository. [Dataset page](https://archive.ics.uci.edu/dataset/228/sms%2Bspam%2Bcollection) · [DOI](https://doi.org/10.24432/C5CC84) · [Official ZIP](https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The notebook reads each line by splitting it at the first tab. The part before the tab says whether the message is spam. The rest is the full message. The data calls regular, non-spam messages **ham**.

I set the notebook to skip missing or blank messages and any rows marked with a label other than `ham` or `spam`. I turned the text into lowercase, replaced punctuation with spaces, and removed extra spaces. I set the notebook to skip all copies if the same cleaned message had different labels. Otherwise, I kept the first copy. This stopped the same cleaned message from appearing in both training and testing.

The official file had the expected **5,574 messages**, with 4,827 regular messages and 747 spam messages. There were no missing or blank fields, and every label was `ham` or `spam`. I found 403 exact copies in the original file. After cleaning, I removed two messages that had become empty and 442 repeat rows. The labels agreed for every group of repeated messages. That left **5,130 different messages** to use.

## How I chose the model

I set aside 1,026 messages for the final test and used the other 4,104 to compare two models. I kept a similar share of spam in each group and used the same five practice tests for both models. Each time, TF-IDF learned which words and word pairs to pay attention to using only the messages used for training. I used the fixed random seed `42` so anyone can make the same split again.

- **Spam precision** asks how many messages marked as spam really were spam.
- **Spam recall** asks how much of the actual spam the model caught.
- **Spam F1** combines precision and recall in one score. It rewards doing well on both.

| Pipeline | Mean spam precision | Mean spam recall | Mean spam F1 |
| --- | ---: | ---: | ---: |
| TF-IDF + Multinomial Naive Bayes | 100.00% | 85.72% | 92.28% |
| TF-IDF + Logistic Regression | 94.10% | 94.05% | **94.03%** |

I chose Logistic Regression because it had the higher average F1 score. In the practice tests, every message Naive Bayes marked as spam really was spam, but it missed about 14% of the spam. Logistic Regression caught about 94% of the spam, and about 6% of the messages it flagged were regular messages.

## Final test results

On the 1,026 messages I set aside, Logistic Regression scored **91.54% spam precision**, **94.44% spam recall**, and **92.97% spam F1**.

| What the message really was | The model said Not spam | The model said Spam |
| --- | ---: | ---: |
| Regular message | 889 | 11 |
| Spam | 7 | 119 |

The model marked **11 regular messages** as spam and missed **7 spam messages**. The notebook also opened the saved model in a new Python session and checked that it gave the same answers and percentages.
