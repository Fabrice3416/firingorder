// Firing Order — audio-thread processor: combustion pulses and valve ticks, sample by sample.
// Loaded by engine-audio.js with audioWorklet.addModule (a separate file keeps the CSP strict).
  class EngineCore extends AudioWorkletProcessor {
    static get parameterDescriptors() {
      return [
        { name: "rpm", defaultValue: 850, minValue: 0, maxValue: 12000, automationRate: "k-rate" },
        { name: "load", defaultValue: 0.2, minValue: 0, maxValue: 1, automationRate: "k-rate" },
        { name: "cut", defaultValue: 0, minValue: 0, maxValue: 1, automationRate: "k-rate" },
      ];
    }
    constructor() {
      super();
      this.phase = 0;
      this.pulses = [];
      this.ticks = [];
      this.clacks = [];                                  // diesel combustion knock ("clatter")
      this.cfg = null;
      this.port.onmessage = e => {
        if (e.data.bang) this.pulses.push({ t: 0, a: e.data.bang, tau: 0.0016 + 0.0016 * Math.random() });   // anti-lag: fuel burning in the exhaust
        else this.cfg = e.data;
      };
    }
    crossed(prev, now, a) {
      return now >= prev ? (a > prev && a <= now) : (a > prev || a <= now);
    }
    process(_in, outputs, p) {
      const comb = outputs[0][0], valve = outputs[1][0], clat = outputs[2] ? outputs[2][0] : null;
      if (!this.cfg) return true;
      const rpm = p.rpm[0], load = p.load[0], cut = p.cut[0] > 0.5;
      const step = rpm / 60 * 360 / sampleRate;
      const { fires, amp, tau, valves } = this.cfg;
      const f = this.cfg.faults || {};
      const tScale = Math.max(0.45, 1 - rpm / 14000);
      for (let i = 0; i < comb.length; i++) {
        const prev = this.phase;
        this.phase = (this.phase + step) % 720;
        for (let k = 0; k < fires.length; k++) {
          if (this.crossed(prev, this.phase, fires[k])) {
            if (cut && Math.random() < 0.7) continue; // rev limiter: skipped combustions
            if (f.miss && f.miss.k === k && Math.random() < f.miss.p) continue; // misfire on one cylinder
            // Random spread between combustions; a rotary "lopes" at idle (port overlap), so it spreads more there.
            const jit = 0.36 + (this.cfg.lope || 0) * Math.max(0, Math.min(1, (2200 - rpm) / 1400));
            let a = amp[k] * (1 - jit / 2 + jit * Math.random()) * (0.35 + 0.65 * load);
            if (f.weak && f.weak.k === k) a *= f.weak.f; // lost compression: a weak cylinder
            this.pulses.push({ t: 0, a, tau: tau[k] * tScale * 0.0022 });
            // Diesel: the fuel ignites all at once after a short delay, a sharp metallic knock that is
            // loudest at idle and light load.
            if (this.cfg.clatter) {
              const lowLoad = 0.55 + 0.45 * (1 - load), idle = 0.6 + 0.4 * Math.max(0, Math.min(1, (2200 - rpm) / 1300));
              this.clacks.push({ t: 0, a: this.cfg.clatter * amp[k] * lowLoad * idle * (0.8 + 0.4 * Math.random()), f: 2300 + 1500 * Math.random() });
            }
          }
        }
        for (let k = 0; k < valves.length; k++) {
          if (this.crossed(prev, this.phase, valves[k])) this.ticks.push({ t: 0, a: (0.5 + 0.5 * Math.random()) * (f.tick || 1) });
        }
        // Worn bearing / rod knock: a deep thump once per crank turn.
        if (f.knock && (this.crossed(prev, this.phase, 90) || this.crossed(prev, this.phase, 450))) {
          this.pulses.push({ t: 0, a: f.knock * (0.8 + 0.4 * Math.random()), tau: 0.006 });
        }
        let c = 0;
        for (let j = this.pulses.length - 1; j >= 0; j--) {
          const q = this.pulses[j], x = q.t / q.tau;
          // pressure bump + a little turbulent noise
          c += q.a * (x * Math.exp(1 - x) + (this.cfg.rasp ?? 0.22) * (Math.random() * 2 - 1) * Math.exp(-x * 0.7));
          q.t += 1 / sampleRate;
          if (q.t > 0.04) this.pulses.splice(j, 1);
        }
        let v = 0;
        for (let j = this.ticks.length - 1; j >= 0; j--) {
          const q = this.ticks[j];
          v += q.a * (Math.random() * 2 - 1) * Math.exp(-q.t / 0.0006);
          q.t += 1 / sampleRate;
          if (q.t > 0.006) this.ticks.splice(j, 1);
        }
        let d = 0;
        for (let j = this.clacks.length - 1; j >= 0; j--) {
          const q = this.clacks[j];
          d += q.a * (Math.sin(2 * Math.PI * q.f * q.t) * Math.exp(-q.t / 0.0012) + 0.5 * (Math.random() * 2 - 1) * Math.exp(-q.t / 0.0007));
          q.t += 1 / sampleRate;
          if (q.t > 0.01) this.clacks.splice(j, 1);
        }
        if (clat) clat[i] = d * 0.35;
        comb[i] = c * 0.5;
        valve[i] = v * 0.35;
      }
      return true;
    }
  }
  registerProcessor("engine-core", EngineCore);
