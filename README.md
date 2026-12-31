# Explainable-Cyber-AI

Faisal Rahman · Offline alert triage research prototype

Why would a model escalate a low-severity alert or dismiss a high-severity one? This experiment compares a logistic model with a severity rule and shows how five synthetic signals contribute to each score.

## Explore the dashboard

Open index.html in your browser. Select **Model vs. rule** and choose an alert. Move the Maintenance match slider between 0 and 1, then reset the inputs. The chart explains the current scenario. Export original scores saves all 1,000 unchanged test alerts with contributions in probability units. Multiply those values by 100 for percentage points.

## Reproduce

Using Python 3.12 in a virtual environment, run the commands below from the project folder. The last command uses Node.js 20 or later.

```sh
python -m pip install -r requirements.txt
python build.py
node test.cjs
```

The build script trains the model and embeds its parameters and test records into dashboard.in to generate index.html. The JavaScript test compares all predictions to Python and checks that the reference plus contributions reconstructs every prediction. It also tests the filters, edits, reset and CSV with a simulated page.

## Synthetic benchmark

The generator samples severity and unusual activity from 0–10, sensor count and asset importance from 1–5, and a binary maintenance match. A fictional logistic reviewer policy samples an escalation decision. Training uses 5,000 alerts (seed 71) and testing uses 1,000 other alerts (seed 83). Features are standardized using the training sample.

| Method | Escalations detected | Missed | False alarms | Correct dismissals |
| --- | ---: | ---: | ---: | ---: |
| Logistic regression at 50% | 221 | 125 | 87 | 567 |
| Severity at least 7 | 193 | 153 | 169 | 485 |

The synthetic policy and fitted model share the same mathematical form. The model also receives more inputs than the rule. These choices favor the model. The experiment measures imitation of simulated review decisions. It cannot establish actual threat detection, operator adoption or response-time savings.

## Interpretation

For five features the dashboard evaluates all 32 subsets. It replaces omitted values with their training means and computes exact Shapley values for that fixed-reference prediction function. Each feature receives its average marginal contribution across input orderings. The chart uses percentage points and rescales to the largest absolute contribution in the current example. The mean reference can include fractional counts. Different references may change the explanation. The contributions do not establish causality.

## Next evaluation

Use authorized, de-identified records and a separate later test period. Compare methods with equal alert budgets, obtain independent analyst feedback and test explanation stability under different references. No live data is included or required.
