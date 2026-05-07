sparc_values = {
    "Stroke 1": {
        "Neck": [-22.5304, -3.8552, -2.3967],
        "Head": [-14.3624, -3.8463, -2.3988],
        "Right Shoulder": [-24.5999, -6.5333, -2.3963],
        "Right Upper Arm": [-8.2258, -7.4628, -2.3906],
        "Right Forearm": [-12.2144, -3.3155, -2.3955],
        "Right Hand": [-3.9740, -37.9587, -2.5027],
        "Left Shoulder": [-21.2344, -3.1604, -2.3967],
        "Left Upper Arm": [-5.6096, -2.7312, -2.4879],
        "Left Forearm": [-2.6310, -3.0411, -2.4939],
        "Left Hand": [-2.8147, -9.0271, -2.3879],
    },
    "Stroke 2": {
        "Neck": [-4.9269, -32.2592, -2.4321],
        "Head": [-4.0217, -30.8201, -2.4405],
        "Right Shoulder": [-4.0593, -12.1958, -2.4254],
        "Right Upper Arm": [-2.5343, -9.5760, -2.4307],
        "Right Forearm": [-2.5737, -16.2914, -2.5490],
        "Right Hand": [-3.5707, -2.8698, -2.4721],
        "Left Shoulder": [-9.6811, -32.0671, -2.4300],
        "Left Upper Arm": [-4.5880, -6.5044, -2.4120],
        "Left Forearm": [-13.9951, -2.9822, -2.4216],
        "Left Hand": [-8.5727, -3.1686, -2.3013],
    },
    "Stroke 3": {
        "Neck": [-2.4227, -8.7300, -2.4310],
        "Head": [-1.9572, -9.6785, -2.4333],
        "Right Shoulder": [-2.4476, -3.1679, -2.4307],
        "Right Upper Arm": [-2.2323, -2.4373, -2.4331],
        "Right Forearm": [-2.1720, -2.5039, -2.4451],
        "Right Hand": [-2.2483, -3.7924, -2.4722],
        "Left Shoulder": [-2.7508, -9.8776, -2.4290],
        "Left Upper Arm": [-2.0117, -2.4100, -2.4322],
        "Left Forearm": [-2.3041, -2.5550, -2.4426],
        "Left Hand": [-3.8588, -4.2598, -2.4467],
    },
    "Healthy 1": {
        "Neck": [-2.2337, -2.2459, -2.4488],
        "Head": [-2.2439, -2.2475, -2.4482],
        "Right Shoulder": [-2.2505, -2.2403, -2.4493],
        "Right Upper Arm": [-2.3160, -2.2484, -2.4508],
        "Right Forearm": [-2.3307, -2.2324, -2.4443],
        "Right Hand": [-2.2702, -2.2096, -2.2804],
        "Left Shoulder": [-2.1994, -2.2529, -2.4488],
        "Left Upper Arm": [-2.0248, -2.2742, -2.5365],
        "Left Forearm": [-2.1168, -2.2305, -2.5252],
        "Left Hand": [-3.0313, -2.2208, -2.4214],
    },
    "Healthy 2": {
        "Neck": [-2.2153, -2.3799, -2.4286],
        "Head": [-2.1814, -2.3767, -2.4307],
        "Right Shoulder": [-2.1662, -2.4609, -2.4281],
        "Right Upper Arm": [-1.8654, -2.4428, -2.4287],
        "Right Forearm": [-1.8809, -2.3442, -2.5423],
        "Right Hand": [-2.0782, -2.5014, -2.5118],
        "Left Shoulder": [-2.2765, -2.3876, -2.4272],
        "Left Upper Arm": [-3.7410, -2.4776, -2.4256],
        "Left Forearm": [-4.3874, -2.5577, -2.5371],
        "Left Hand": [-3.0947, -2.5520, -2.5349],
    },
    "Healthy 3": {
        "Neck": [-2.4124, -2.3126, -2.5230],
        "Head": [-2.4091, -2.2973, -2.5239],
        "Right Shoulder": [-2.4157, -2.3074, -2.5230],
        "Right Upper Arm": [-2.4033, -2.2271, -2.5252],
        "Right Forearm": [-2.4240, -2.2202, -2.5321],
        "Right Hand": [-2.4079, -2.2352, -3.0032],
        "Left Shoulder": [-2.4129, -2.3271, -2.5230],
        "Left Upper Arm": [-2.4203, -2.4103, -2.5258],
        "Left Forearm": [-2.4757, -2.3980, -2.4403],
        "Left Hand": [-2.4248, -2.2603, -2.5647],
    },
}

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# === STEP 2: Convert to long-format DataFrame ===
records = []
for participant, segments in sparc_values.items():
    for segment, values in segments.items():
        for axis, value in zip(['x', 'y', 'z'], values):
            records.append({
                "Participant": participant,
                "Group": "Healthy" if "Healthy" in participant else "Stroke",
                "Segment": segment,
                "Axis": axis,
                "SPARC": value
            })

df = pd.DataFrame(records)

# === STEP 3: Choose your plot ===

# 👉 Option A: Boxplot across segments
plt.figure(figsize=(14, 6))
sns.boxplot(data=df, x="Segment", y="SPARC", hue="Group")
plt.title("SPARC Smoothness by Segment (Stroke vs Healthy)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# 👉 Option B: Barplot of mean SPARC per segment per group
plt.figure(figsize=(14, 6))
sns.barplot(data=df, x="Segment", y="SPARC", hue="Group", ci="sd", estimator="mean")
plt.title("Mean SPARC per Segment (±SD)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# 👉 Option C: Focus on one segment (e.g., Left Hand)
segment_focus = "Left Hand"
plt.figure(figsize=(6, 4))
sns.boxplot(data=df[df["Segment"] == segment_focus], x="Group", y="SPARC", hue="Axis")
plt.title(f"SPARC in {segment_focus} by Axis")
plt.grid(True)
plt.tight_layout()
plt.show()
