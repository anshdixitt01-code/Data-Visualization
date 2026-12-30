# Titanic | Who travelled and who survived?

Among 891 passengers, 63.0% in first class survived, compared with 24.2% in third class. The group heatmap shows how much the rates vary within each class. For instance, 50.0% of third-class women and 13.5% of third-class men survived.

![Six Titanic charts](dashboard.png)

## Run locally

Open this folder in VS Code with Python 3.12. In the terminal run

```
python -m pip install -r requirements.txt
python charts.py
```

The script saves dashboard.png and correlations.csv alongside charts.py.

## Reading the charts

- The histogram and scatter plot use the 714 passengers with recorded ages. Each point represents a passenger. Overlapping dots can obscure repeated fares.
- The box plot compares fares. Both fare axes use a symmetric log scale to show zero fares and high outliers together.
- The bar chart compares overall class rates. The survival heatmap splits those groups by recorded sex.
- The Pearson matrix uses available pairs. Higher class codes indicate lower ticket classes. SibSp counts siblings and spouses, Parch counts parents and children. Associations cannot establish causation.

[Source dataset](https://github.com/datasciencedojo/datasets/blob/master/titanic.csv)
