{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2d39a84b-09a1-4ac6-8939-58e39639e82a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      " * Serving Flask app '__main__'\n",
      " * Debug mode: off\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.\n",
      " * Running on http://127.0.0.1:5000\n",
      "Press CTRL+C to quit\n",
      "127.0.0.1 - - [02/May/2026 16:04:56] \"GET / HTTP/1.1\" 200 -\n",
      "127.0.0.1 - - [02/May/2026 16:04:57] \"GET /favicon.ico HTTP/1.1\" 404 -\n",
      "C:\\Users\\saksh\\anaconda3\\Lib\\site-packages\\sklearn\\preprocessing\\_encoders.py:261: UserWarning: Found unknown categories in columns [3, 5] during transform. These unknown categories will be encoded as all zeros\n",
      "  warnings.warn(msg, UserWarning)\n",
      "127.0.0.1 - - [02/May/2026 16:05:06] \"POST / HTTP/1.1\" 200 -\n"
     ]
    }
   ],
   "source": [
    "from flask import Flask, render_template, request\n",
    "import pandas as pd\n",
    "import joblib\n",
    "\n",
    "app = Flask(__name__)\n",
    "\n",
    "model = joblib.load(\"kmeans_model.pkl\")\n",
    "pipeline = joblib.load(\"kmeans_preprocess_pipeline.pkl\")\n",
    "\n",
    "cluster_names = {\n",
    "    0: \"Loyal Regular\",\n",
    "    1: \"Budget Conscious\",\n",
    "    2: \"Occasional Buyer\",\n",
    "    3: \"High Value\",\n",
    "    4: \"At Risk\"\n",
    "}\n",
    "\n",
    "@app.route(\"/\", methods=[\"GET\", \"POST\"])\n",
    "def home():\n",
    "    prediction = \"\"\n",
    "    table = \"\"\n",
    "\n",
    "    if request.method == \"POST\":\n",
    "        file = request.files.get(\"file\")\n",
    "\n",
    "        if file and file.filename != \"\":\n",
    "            try:\n",
    "                if file.filename.endswith(\".csv\"):\n",
    "                    df = pd.read_csv(file)\n",
    "                elif file.filename.endswith(\".xlsx\"):\n",
    "                    df = pd.read_excel(file)\n",
    "                else:\n",
    "                    prediction = \"Please upload CSV or Excel file only.\"\n",
    "                    return render_template(\"index.html\", prediction=prediction, table=table)\n",
    "\n",
    "                transformed = pipeline.transform(df)\n",
    "                clusters = model.predict(transformed)\n",
    "\n",
    "                df[\"Cluster_Number\"] = clusters\n",
    "                df[\"Customer_Segment\"] = [\n",
    "                    cluster_names.get(int(cluster), \"Unknown Segment\")\n",
    "                    for cluster in clusters\n",
    "                ]\n",
    "\n",
    "                prediction = \"Prediction completed successfully.\"\n",
    "                table = df.head(10).to_html(index=False)\n",
    "\n",
    "            except Exception as e:\n",
    "                prediction = \"Error: \" + str(e)\n",
    "\n",
    "    return render_template(\"index.html\", prediction=prediction, table=table)\n",
    "\n",
    "app.run(debug=False, use_reloader=False)"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
