import math

import numpy as np

from algorithms.Rungekutta import RungeKutta
from models import Machine


class Simulator:
    def __init__(self, pas: float = 0.5):
        self.pas = pas

    def simuler_usure_finale(
        self,
        machine: Machine,
        temps_final: float,
        cadence: float | None = None,
        alpha: float | None = None,
        beta: float | None = None,
    ) -> float:
        cadence_actuelle = cadence if cadence is not None else machine.capacite_production
        alpha_actuel = alpha if alpha is not None else machine.alpha
        beta_actuel = beta if beta is not None else machine.beta
        simulateur = RungeKutta(0, temps_final, self.pas, alpha_actuel, beta_actuel)
        return simulateur.calculer_usure(machine.taux_usure, cadence_actuelle)

    def simuler_evolution_usure(
        self,
        machine: Machine,
        temps_final: float,
        cadence: float | None = None,
        alpha: float | None = None,
        beta: float | None = None,
    ) -> tuple[list[float], list[float]]:
        cadence_actuelle = cadence if cadence is not None else machine.capacite_production
        alpha_actuel = alpha if alpha is not None else machine.alpha
        beta_actuel = beta if beta is not None else machine.beta
        simulateur = RungeKutta(0, temps_final, self.pas, alpha_actuel, beta_actuel)

        temps = [simulateur.a]
        usures = [machine.taux_usure]
        usure = machine.taux_usure

        for i in range(1, simulateur.N + 1):
            k1 = simulateur.h * simulateur.fonction(usure, cadence_actuelle)
            k2 = simulateur.h * simulateur.fonction(usure + k1 / 2, cadence_actuelle)
            k3 = simulateur.h * simulateur.fonction(usure + k2 / 2, cadence_actuelle)
            k4 = simulateur.h * simulateur.fonction(usure + k3, cadence_actuelle)

            usure = usure + (1 / 6) * (k1 + 2 * k2 + 2 * k3 + k4)
            temps.append(simulateur.a + i * simulateur.h)
            usures.append(usure)

        return temps, usures

    def usure_exacte(
        self,
        temps: float,
        usure_initiale: float,
        alpha: float,
        beta: float,
        cadence: float,
    ) -> float:
        # Solution de dU/dt = alpha * cadence + beta * U
        if beta == 0:
            return usure_initiale + alpha * cadence * temps
        return (
            usure_initiale + alpha * cadence / beta
        ) * math.exp(beta * temps) - alpha * cadence / beta

    def evolution_usure_exacte(
        self,
        machine: Machine,
        temps_final: float,
        cadence: float | None = None,
        nb_points: int = 200,
        alpha: float | None = None,
        beta: float | None = None,
    ) -> tuple[list[float], list[float]]:
        cadence_actuelle = cadence if cadence is not None else machine.capacite_production
        alpha_actuel = alpha if alpha is not None else machine.alpha
        beta_actuel = beta if beta is not None else machine.beta
        temps = np.linspace(0, temps_final, nb_points)
        usures = [
            self.usure_exacte(t, machine.taux_usure, alpha_actuel, beta_actuel, cadence_actuelle)
            for t in temps
        ]
        return temps.tolist(), usures

    def erreur_approximation(
        self,
        machine: Machine,
        temps_final: float,
        cadence: float | None = None,
    ) -> tuple[list[float], list[float]]:
        cadence_actuelle = cadence if cadence is not None else machine.capacite_production
        temps_rk, usures_rk = self.simuler_evolution_usure(machine, temps_final, cadence)
        erreurs = [
            abs(
                usure_rk
                - self.usure_exacte(t, machine.taux_usure, machine.alpha, machine.beta, cadence_actuelle)
            )
            for t, usure_rk in zip(temps_rk, usures_rk)
        ]
        return temps_rk, erreurs

    def comparer_machines(
        self,
        machines: list[Machine],
        temps_final: float,
        cadences: dict[int, float] | None = None,
        coefficients: dict[int, tuple[float, float]] | None = None,
    ) -> dict[str, float]:
        resultats = {}
        for machine in machines:
            cadence = cadences.get(machine.id_machine) if cadences else None
            coeffs = coefficients.get(machine.id_machine) if coefficients else (None, None)
            alpha, beta = coeffs if coeffs else (None, None)
            resultats[machine.nom_machine] = self.simuler_usure_finale(
                machine, temps_final, cadence, alpha, beta
            )
        return resultats
