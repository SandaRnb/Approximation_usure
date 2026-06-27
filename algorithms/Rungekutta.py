class RungeKutta:

    def __init__(self, a, b, h, alpha_systeme, beta_systeme):
        self.a = a
        self.b = b
        self.h = h
        self.alpha_sys = alpha_systeme
        self.beta_sys = beta_systeme
        self.N = round((b - a) / h)

    def fonction(self, u, cadence):
        #Équation différentielle de l'usure : dU/dt = alpha * Cadence + beta * U
        return (self.alpha_sys * cadence) + (self.beta_sys * u)

    def calculer_usure(self, u_initial, cadence_actuelle):
        self.t = self.a
        self.w = u_initial

        for i in range(1, self.N + 1):
            k1 = self.h * self.fonction(self.w, cadence_actuelle)
            k2 = self.h * self.fonction(self.w + k1 / 2, cadence_actuelle)
            k3 = self.h * self.fonction(self.w + k2 / 2, cadence_actuelle)
            k4 = self.h * self.fonction(self.w + k3, cadence_actuelle)

            self.w = self.w + (1 / 6) * (k1 + 2 * k2 + 2 * k3 + k4)
            self.t = self.a + i * self.h

        return self.w
