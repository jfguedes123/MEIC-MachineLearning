X_all = data[numeric_features].values

models = {}
metrics = {}

for aw in PLAYER_AWARDS:
    if aw not in data.columns:
        continue

    y = data[aw].values
    n_pos = int(y.sum())
    if n_pos == 0:
        continue

    clf = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            (
                "clf",
                RandomForestClassifier(
                    n_estimators=200,
                    max_depth=6,
                    random_state=42,
                    class_weight="balanced",
                    n_jobs=-1,
                ),
            ),
        ]
    )

    if n_pos >= 3:
        X_train, X_test, y_train, y_test = train_test_split(
            X_all,
            y,
            test_size=0.2,   # 80/20 split
            stratify=y,
            random_state=42,
        )
        clf.fit(X_train, y_train)
        y_pred = clf.predict(X_test)
        y_proba = clf.predict_proba(X_test)[:, 1]

        try:
            auc = roc_auc_score(y_test, y_proba)
        except ValueError:
            auc = np.nan

        acc = float((y_pred == y_test).mean())
    else:
        clf.fit(X_all, y)
        auc = np.nan
        acc = np.nan

    models[aw] = clf
    metrics[aw] = {
        "support_pos": n_pos,
        "auc": float(auc) if not np.isnan(auc) else None,
        "acc": float(acc) if not np.isnan(acc) else None,
    }

metrics
