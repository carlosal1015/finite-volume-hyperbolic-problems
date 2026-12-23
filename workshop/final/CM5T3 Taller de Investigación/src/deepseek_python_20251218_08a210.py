# La forma de 'waves' es: (num_eqn, num_waves, num_rp)
waves = np.empty((self.num_eqn, self.num_waves, num_rp))
# La forma de 's' (velocidades) es: (num_waves, num_rp)
s = np.empty((self.num_waves, num_rp))