# ================= config.py =================
# Percentage of traffic sent to the Challenger model (Random Forest).
# Remaining traffic goes to the Champion (Logistic Regression).
# e.g. 0.10 = 10% Challenger, 90% Champion
CHALLENGER_TRAFFIC_PERCENT = 0.20