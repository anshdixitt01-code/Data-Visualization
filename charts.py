from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

folder = Path(__file__).parent
df = pd.read_csv(folder / "titanic.csv")
sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(3, 2, figsize=(14, 14), layout="constrained")
fig.suptitle("Titanic   /   Who travelled and who survived?", fontsize=21, weight="bold")
sns.histplot(data=df, x="Age", binwidth=5, color="#147c80", ax=ax[0,0])
ax[0,0].set(title="Passenger ages • 714 recorded", xlabel="Age in years", ylabel="Passengers")
sns.boxplot(data=df, x="Pclass", y="Fare", color="#e5ac65", ax=ax[0,1])
ax[0,1].set(yscale="symlog", title="Ticket fares by class • symmetric log scale", xlabel="Ticket class")
rates = df.pivot_table(index="Sex", columns="Pclass", values="Survived")
sns.heatmap(rates, annot=True, fmt=".1%", cmap="GnBu", vmin=0, vmax=1, ax=ax[1,0])
ax[1,0].set(title="Survival rate within each group", xlabel="Ticket class", ylabel="")
corr = df[["Survived","Pclass","Age","Fare","SibSp","Parch"]].corr()
corr.to_csv(folder / "correlations.csv")
sns.heatmap(corr, annot=True, fmt=".2f", cmap="vlag", vmin=-1, vmax=1, ax=ax[1,1])
ax[1,1].set_title("Pearson correlations • available pairs")

palette = {1: "#146865", 2: "#be5a20", 3: "#63529a"}
survival = df.groupby("Pclass").Survived.mean() * 100
bars = ax[2,0].bar(["First", "Second", "Third"], survival, color=list(palette.values()), width=0.6)
ax[2,0].bar_label(bars, fmt="%.1f%%", padding=4)
ax[2,0].set(title="Survival by ticket class", ylabel="Survival (%)", ylim=(0,100))
sns.scatterplot(data=df, x="Age", y="Fare", hue="Pclass", palette=palette,
                alpha=0.6, s=32, ax=ax[2,1])
ax[2,1].set(title="Age and fare by class", xlabel="Age in years", ylabel="Fare (symmetric log scale)", yscale="symlog")
ax[2,1].legend(title="Class", loc="lower right")
fig.savefig(folder / "dashboard.png", dpi=150)
plt.close(fig)
print("Saved dashboard.png and correlations.csv")
