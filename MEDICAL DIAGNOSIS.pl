% --- Facts ---
symptom(fever).
symptom(cough).
symptom(headache).
symptom(rash).
symptom(fatigue).

% --- Rules ---
disease(flu) :- symptom(fever), symptom(cough), symptom(headache).
disease(measles) :- symptom(fever), symptom(rash).
disease(covid) :- symptom(fever), symptom(cough), symptom(fatigue).

% --- Diagnosis Rule ---
diagnose(D) :- disease(D).
