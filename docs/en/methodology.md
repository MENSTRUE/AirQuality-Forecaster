# Methodology and forecasting contract

The forecast predicts one PM2.5 value at target time `t`, with forecast origin `t−24h`. Each input row contains nine columns in exact order: `station,lag24,lag48,lag72,lag168,hour_sin,hour_cos,doy_sin,doy_cos`. Historical input lags refer to target time t; all readings are at or before origin. Calendar encodings refer to target timestamp in Asia/Jakarta timezone. The station integer is the source index, **not** a categorical city name.

From source R00: verify shapes/metadata → combine obs mask with finite `X_obs` → maintain missing as NaN → require target and four historical readings available → chronological target-index split → train-only fit → select lowest validation RMSE → freeze champion → held-out test once. Never use `X_true` or future observed weather. Ridge uses one-hot station encoding and StandardScaler through a ColumnTransformer; HGB is trained directly on the nine numeric features without that Ridge preprocessing. Baseline predicts lag24.

HGB hyperparameters: max_iter 180, max_leaf_nodes 20, learning_rate .055, l2_regularization 5, random_state 42. Ridge alpha 20. API clamps outputs below zero to zero. This is regression, not classification: there is no class order, confusion matrix, or precision/recall. No calibrated prediction interval or uncertainty estimate is provided.
