# Matching Algorithm

The `ml-service` computes compatibility scores and lifestyle conflicts across three modes:

1. **Individual Matching**: Pairwise feature extraction (`feature_engineering.py`), compatibility prediction (`predictor.py`), and conflict detection (`conflict_analyzer.py`).
2. **Group Matching**: Aggregates compatibility scores and potential conflicts between a candidate and every existing member of a co-renter group.
3. **Property Matching**: Evaluates property listings against user budget and housing constraints.
