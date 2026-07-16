import random
import numpy as np
import pandas as pd

from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

N = 20000

crime_types = {
    "Fraud": 45,
    "Money Laundering": 120,
    "Tax Evasion": 70,
    "Corruption": 150,
    "Forgery": 35,
    "Insurance Fraud": 55,
    "Cyber Fraud": 80
}

investigators = [
    "John Smith",
    "Emma Brown",
    "Michael Davis",
    "Olivia Wilson",
    "David Miller",
    "Sophia Taylor",
    "Daniel Moore",
    "James White"
]

departments = [
    "Financial Crimes",
    "Tax Investigation",
    "AML",
    "Cyber Crime"
]

regions = [
    "North",
    "South",
    "East",
    "West",
    "Central"
]

rows = []

base_date = datetime(2024,1,1)

for i in range(N):

    case = f"CASE-{100000+i}"

    client = f"CLIENT-{random.randint(1000,9999)}"

    crime = random.choice(list(crime_types.keys()))

    priority = random.choices(
        ["Low","Medium","High","Critical"],
        weights=[25,40,25,10]
    )[0]

    investigator = random.choice(investigators)

    department = random.choice(departments)

    region = random.choice(regions)

    estimated_loss = round(
        np.random.lognormal(mean=11,sigma=0.8),2
    )

    suspects = random.randint(1,12)

    documents = random.randint(20,1500)

    previous = random.randint(0,8)

    international = np.random.choice([0,1],p=[0.85,0.15])

    witnesses = random.randint(0,15)

    evidence = random.randint(20,100)

    open_date = base_date + timedelta(
        days=random.randint(0,365),
        hours=random.randint(0,23),
        minutes=random.randint(0,59)
    )

    #########################################################
    # Investigation duration
    #########################################################

    duration = crime_types[crime]

    duration += suspects * 4

    duration += documents / 35

    duration += previous * 2

    duration += witnesses * 2

    if international:
        duration += 90

    if evidence > 80:
        duration -= 20

    if priority == "High":
        duration *= 0.85

    if priority == "Critical":
        duration *= 0.70

    duration += np.random.normal(0,8)

    duration = max(duration,5)

    finish = open_date + timedelta(days=float(duration))

    rows.append({

        "CaseID":case,

        "ClientID":client,

        "CrimeType":crime,

        "CasePriority":priority,

        "Department":department,

        "Region":region,

        "Investigator":investigator,

        "EstimatedLossEUR":estimated_loss,

        "NumberOfSuspects":suspects,

        "NumberOfDocuments":documents,

        "PreviousOffences":previous,

        "InternationalCase":international,

        "Witnesses":witnesses,

        "EvidenceScore":evidence,

        "OpenDateTime":open_date,

        "FinishDateTime":finish

    })

df = pd.DataFrame(rows)

df.to_csv("economic_crime_cases.csv",index=False)