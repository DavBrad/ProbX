Example program in ProbX


model diagnosis:
    # Prior probabilities over diseases
    p_flu     ~ Beta(2, 5)
    p_cold    ~ Beta(3, 4)
    p_healthy ~ Beta(5, 2)

    # Symptom likelihoods given each disease
    fever     ~ Bernoulli(p_flu * 0.9 + p_cold * 0.4)
    cough     ~ Bernoulli(p_flu * 0.6 + p_cold * 0.8)
    fatigue   ~ Bernoulli(p_flu * 0.8 + p_cold * 0.3)

    # Observe actual patient symptoms
    observe fever   | Bernoulli(0.95)
    observe cough   | Bernoulli(0.30)
    observe fatigue | Bernoulli(0.90)

    return p_flu, p_cold, p_healthy
Running this would give you the posterior distribution over p_flu, p_cold, p_healthy.
Essentially, the probability of each diagnosis given the observed symptoms.

