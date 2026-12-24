// ---- Flix Atış: a body, a whistle and nine places. No two worlds share a tune, a metre or a lead ----
const SES = (() => {
  // Flix Atış is played by a body first: stomps, palms, whistles. Every world then brings its own metre, scale, tune and lead instrument.
  const ins = ({make, norm, modal, sin, exp, TAU, SR, rnd, lp, reson, osc, table, sawH, drop, burst, add}) => {
    const odd = [1, 0, .75, 0, .5, 0, .14, 0, .1], reed = table(odd), saw = table(sawH(22)), acc = table([1, .7, .5, .42, .3, .22, .12, .1]);
    return {
      stomp: [() => add(SR * .3, [drop(.25, 130, 52, 30, 14, .6), 1], [burst(.05, 700, 1, 40), .35])], palm: [() => add(SR * .12, [burst(.09, 1500, 1.4, 45), 1], [burst(.05, 620, 2, 60), .6])],
      clar: [(f) => { const o = osc(reed), l = lp(.4); return norm(make(1.1, (t) => l(o(f * (1 + .007 * sin(TAU * 5.4 * t) * Math.min(1, t * 4) - .03 * exp(-t * 40))) + .03 * rnd()) * Math.min(1, t * 45) * Math.pow(1 - t / 1.1, .6))); }, [57, 65, 73, 81]],
      bow: [(f) => { const o = osc(saw), r = reson(), r2 = reson(), l = lp(.5); return norm(make(.9, (t) => { const x = o(f * (1 + .012 * sin(TAU * 6.4 * t) * Math.min(1, t * 5))) + .12 * rnd(); return l(r(x, 900, 3) + .8 * r2(x, 2400, 4) + .3 * x) * Math.min(1, t * 30) * Math.pow(1 - t / .9, .5); })); }, [62, 70, 78, 86]],
      acc: [(f) => { const a = osc(acc), b = osc(acc), c = osc(acc); return norm(make(1.2, (t) => (a(f) + b(f * 1.007) + .6 * c(f * .5)) * Math.min(1, t * 28) * Math.pow(1 - t / 1.2, .45) * (1 + .08 * sin(TAU * 6 * t)))); }, [50, 60, 70, 80]],
      ther: [(f) => { let p = 0; return norm(make(1.8, (t) => { p += f * (1 - .06 * exp(-t * 9) + .014 * sin(TAU * 5.8 * t) * Math.min(1, t * 2)) / SR; return (sin(TAU * p) + .16 * sin(TAU * 2 * p)) * Math.min(1, t * 12) * Math.pow(1 - t / 1.8, .7); })); }, [62, 74, 86]],
      balaf: [(f) => add(SR * .8, [modal(f, .8, [[1, 1, 8], [3.9, .35, 22], [9.2, .12, 40]], .5), 1], [norm(make(.3, (t) => Math.sign(sin(TAU * f * 2 * t)) * exp(-t * 18) * rnd())), .09]), [55, 67, 79]],
      talk: [() => { let p = 0; return norm(make(.5, (t) => { p += (120 + 110 * sin(Math.PI * Math.min(1, t * 2.6))) / SR; return sin(TAU * p) * exp(-t * 6) * Math.min(1, t * 200); })); }],
      stick: [() => modal(1180, .14, [[1, 1, 38], [1.71, .7, 52], [3.1, .3, 80]], .9)], wash: [() => { const r = reson(); return norm(make(.13, (t) => r(rnd() * (sin(TAU * 62 * t) > 0 ? 1 : .15), 3600, 1.2) * Math.pow(1 - t / .13, .8))); }],
      taiko: [() => add(SR * 1.1, [drop(1, 118, 56, 16, 4.6, .5), 1], [burst(.06, 480, 1, 50), .5])], sho: [(f) => norm(make(3, (t) => { let s = 0; for (const [k, v] of [[1, 1], [1.5, .7], [2, .6], [2.25, .45], [3, .3]]) s += v * sin(TAU * f * k * t + k) * (1 + .1 * sin(TAU * .6 * k * t)); return s * Math.min(1, t * 1.6) * Math.min(1, (3 - t) * 1.2); })), [62]],
      surdo: [() => drop(.5, 96, 58, 18, 7, .3)], shaker: [() => { const r = reson(); return norm(make(.09, (t) => r(rnd(), 6200, 1.2) * sin(Math.PI * t / .09))); }],
    };
  };
  const _ = '', body = (v) => [{i: 'stomp', v: .5 * v, p: ['x.......x.x.....']}, {i: 'palm', v: .3 * v, rv: .2, p: ['....x.......x.oo', '....x..o....x...']}];
  const songs = {
    // menu: somebody on the street, whistling to their own claps
    menu: {g: 1.35, bpm: 92, root: 62, scale: 'maj', sw: .22, bars: 8, ch: [0, 0, 3, 4], t: [...body(.8), {i: 'whistle', v: .26, rv: .5, p: ['4..2..0.2...4...', '7..6..4.5.......', '5..3..1.3...5...', '4.2.1...........', '4..2..0.2...4...', '7..9..b.9...7...', '5.5.6.5.4...1...', '0...............']}, {i: 'bass', v: .26, c: 1, o: -24, p: ['0.....0...4.....']}, {i: 'shaker', v: .1, pan: .4, p: ['..x...x...x...x.']}]},
    // street: a Roman 9/8, two, two, two, three
    sokak: {bpm: 126, root: 57, scale: 'hic', beat: 18, acc: 'x...x...x...x.....', bars: 8, push: .06, ch: [0, 0, 1, 0, 3, 3, 1, 0], t: [{i: 'dum', v: .55, p: ['x.......x...x.....']}, {i: 'tek', v: .3, pan: .25, p: ['....x.o....o..x.x.', '..o.x...x..o..x.xo']}, {i: 'palm', v: .22, l: .4, p: ['x...x...x...x..x..']}, {i: 'acc', v: .12, c: 1, k: [0, 2, 4], len: .9, pan: -.3, p: ['....x.......x.....']}, {i: 'bass', v: .32, c: 1, o: -24, p: ['0.......4...0...2.']},
      {i: 'clar', v: .24, rv: .35, o: 12, p: ['4.5.4.3.2...1.2.3.', '4...4...2.1.0.....', '5.6.5.4.3...2.3.4.', '4.3.2.1.0.........', '7.8.7.6.5...4.5.6.', '7...5...4.3.2.....', '3.4.3.2.1...2.1.0.', '0.................']}]},
    // Black Sea seven-eight on a bowed kemençe
    turkiye: {bpm: 148, root: 62, scale: 'min', beat: 14, acc: 'x...x...x.....', bars: 8, ch: [0, 0, 6, 6, 5, 5, 6, 0], t: [{i: 'taiko', v: .42, p: ['x.......x.....']}, {i: 'tek', v: .26, pan: .3, p: ['....x.....x.x.', '..o.x...o.x.x.']}, {i: 'bow', v: .13, p: ['0...0...0...0.'], o: 0, pan: -.35}, {i: 'bass', v: .3, c: 1, o: -24, p: ['0...4...0.....']}, {i: 'bow', v: .25, rv: .25, o: 12, p: ['0.2.4.4.3.4.3.', '2.3.2.1.0.1.2.', '1.2.3.3.2.3.2.', '1...1...1.....', '5.4.3.4.2.3.4.', '3.2.1.2.0.1.2.', '1.2.1.0.1...2.', '0...0...0.....']}]},
    // back porch: banjo rolls, washboard, stomp
    amerika: {g: 1.2, bpm: 116, root: 55, scale: [0, 2, 4, 7, 9], bars: 8, ch: [0, 0, 3, 0, 0, 3, 2, 0], t: [{i: 'stomp', v: .5, p: ['x...x...x...x...']}, {i: 'wash', v: .22, pan: .3, p: ['..x.o.x...x.o.xo']}, {i: 'banjo', v: .2, c: 1, pan: -.25, p: ['0.2.4.5.2.4.5.7.', '5.4.2.0.4.2.5.4.']}, {i: 'bass', v: .34, c: 1, o: -24, p: ['0.......2.......']}, {i: 'bow', v: .2, o: 12, rv: .2, p: ['2..3..2.0.......', '0..1..2.3...2...', '5..4..3.2...3...', '2...............', '2..3..5.7.......', '5..4..3.2...0...', '1..2..1.0.......', '0...............']}]},
    // a musette waltz on the accordion
    avrupa: {g: 1.3, bpm: 152, root: 60, scale: 'maj', beat: 12, acc: 'x...........', bars: 8, ch: [0, 0, 1, 4, 1, 4, 0, 0], t: [{i: 'bass', v: .36, c: 1, o: -24, p: ['0...........', '4...........']}, {i: 'nylon', v: .16, c: 1, k: [0, 2, 4], pan: -.3, len: 1.6, p: ['....x...x...']}, {i: 'snap', v: .1, pan: .3, p: ['....x...x...']}, {i: 'acc', v: .2, rv: .3, o: 12, len: 3, p: ['4...3...4...', '7.......4...', '5...4...5...', '8...........', '3...2...3...', '6.......4...', '4.5.4.3.2.1.', '0...........']}]},
    // five notes and silence
    asya: {g: 1.9, bpm: 76, root: 62, scale: [0, 2, 3, 7, 8], bars: 8, ch: [0], t: [{i: 'sho', v: .12, rv: .6, p: ['0...............', _]}, {i: 'taiko', v: .42, rv: .4, p: ['x...............', '..........o...x.', 'x.......o.......', '..........ooooxx']}, {i: 'koto', v: .26, rv: .45, p: ['0.....2.3.......', '5...4.3.........', '3.....4.5..7....', '5...............', '7..8..7.5.......', '4...3.2.........', '3.2.1.0.........', _]}, {i: 'koto', v: .14, o: -12, pan: -.35, p: ['0...3...5...3...']}, {i: 'flute', v: .15, rv: .7, l: .4, p: [_, '........7.......', _, '....8...7.......']}]},
    // clap sticks over a drone, triplets walking
    avustralya: {g: 1.2, bpm: 132, root: 57, scale: [0, 2, 5, 7, 10], beat: 24, acc: 'x.....', bars: 4, ch: [0], t: [{i: 'didge', v: .1, o: -24, p: ['0...........0.......0...', '0.......0...0...........']}, {i: 'stick', v: .28, rv: .25, p: ['x.....x.....x.....x.....', 'x.....x.....x..x..x..x..']}, {i: 'stomp', v: .36, l: .3, p: ['x...........x...........']}, {i: 'whistle', v: .17, rv: .5, o: 12, p: ['0.....2.....4...3...2...', '1.....0.................', '4.....5.....4...2...1...', '2.....0.................']}, {i: 'balaf', v: .14, pan: -.3, l: .35, p: ['0...2...4...2...1...2...']}]},
    // three against two on the balafon
    afrika: {g: 1.5, bpm: 168, root: 55, scale: [0, 2, 4, 7, 9], beat: 24, acc: 'x.....', bars: 4, ch: [0, 0, 3, 0], t: [{i: 'balaf', v: .24, c: 1, pan: -.25, p: ['5...4...2...5...4...2...', '5...7...5...4...2...4...']}, {i: 'balaf', v: .22, c: 1, o: -12, pan: .25, p: ['0.....2.....0.....4.....']}, {i: 'talk', v: .36, p: ['x...........x.....x.....', 'x.........x.......x...x.']}, {i: 'stick', v: .16, pan: .4, p: ['x...x.x...x...x...x.....']}, {i: 'shaker', v: .13, p: ['x.o.x.o.x.o.x.o.x.o.x.o.']}, {i: 'hey', v: .13, rv: .3, l: .5, p: [_, '..................x.....']}, {i: 'kalimba', v: .24, rv: .3, o: 12, p: ['7.....5...4...5.........', '7.....8...7...5.........', '4.....5...4...2.........', '0.......................']}]},
    // ten slow beats of ice
    antarktika: {g: 1.6, bpm: 72, root: 64, scale: 'lyd', beat: 20, acc: 'x.........', bars: 4, ch: [0, 1, 0, 4], t: [{i: 'glass', v: .16, c: 1, rv: .7, p: ['0.....4...8.........', '4.....7...9.........']}, {i: 'sho', v: .07, o: 0, rv: .6, p: ['0...................']}, {i: 'bell', v: .1, o: 12, pan: .35, rv: .7, p: ['............7...4...', '................9...']}, {i: 'bass', v: .2, c: 1, o: -24, p: ['0.........4.........']}, {i: 'shaker', v: .07, pan: -.4, p: ['x.o.x.o.x.o.x.o.x.o.']}, {i: 'flute', v: .15, rv: .7, o: 12, p: ['4.........6.........', '7...................', '8.........7...6.....', '4...................']}]},
    // a theremin over a machine pulse
    uzay: {g: 1.6, bpm: 124, root: 57, scale: 'dor', bars: 8, ch: [0, 0, 5, 5, 3, 3, 4, 4], t: [{i: 'kick', v: .42, p: ['x...x...x...x...']}, {i: 'acid', v: .2, c: 1, o: -12, p: ['0.0.7.0.0.4.0.6.', '0.0.7.0.0.4.2.1.']}, {i: 'hat', v: .1, pan: .3, p: ['..x...x...x...x.']}, {i: 'ther', v: .2, rv: .6, p: ['4...............', '7.......6.......', '5...............', _, '3.......4.......', '5...............', '6.......4.......', _]}, {i: 'glass', v: .08, o: 12, pan: -.4, rv: .5, p: ['7..4..2.7..4..2.']}]},
  };
  return FlixSes({ins, songs, sig: [0, 4, 7, 9, 12], sigT: [0, .8, 1.6, 3, 4], home: 'menu', musicVol: 0.5, busy: () => typeof state !== 'undefined' && state === 'play', fx: ['swish', 'tek', 'boing', 'thud', 'bell', 'kalimba', 'air', 'brass', 'crash', 'clap', 'marimba', 'whistle', 'wood', 'cat', 'dog', 'hey', 'hey2', 'yay', 'coin', 'palm', 'stomp']});
})();
const ANI_VOICE = {normal: 0, tavsan: 'squeak', ordek: 'duck', kurbaga: 'frog', dino: 'roar', penguen: 'peng', tilki: 'squeak', koala: 'squeak', panda: 'roar', kanguru: 'squeak', tavuk: 'chick', zurafa: 'squeak'};
const aniVoice = (d) => { const k = aniSkin().id; if (k !== 'normal') return ANI_VOICE[k] || d; if (CUR_THEME === 'uzay') return 'beep'; return LOCAL_ANI[CUR_THEME] ? ANI_VOICE[LOCAL_ANI[CUR_THEME]] || d : d; };
const SFX = {
  launch(p) { SES.level(0.8); SES.hit('swish', 60, {v: 0.45 + p * 0.3, rate: 0.8 + p * 0.5}); SES.hit('tek', 60, {v: 0.5, rate: 0.8}); SES.hit('boing', 60, {v: 0.22, rate: 0.8 + p * 0.4}); },
  star(k) { const o = {v: 0.3, rv: 0.5}; SES.hit('bell', SES.deg(k, 1), o); SES.hit('kalimba', SES.deg(k + 1, 1), {...o, v: 0.34, t: 0.06}); SES.hit('bell', SES.deg(k + 2, 1), {...o, v: 0.22, t: 0.13}); SES.level(0.65 + k * 0.15); },
  bounce() { SES.hit('boing', 60, {v: 0.42, j: 0.2}); SES.hit('dum', 60, {v: 0.3, rate: 1.4}); },
  thud(v) { SES.hit('thud', 60, {v: Math.min(0.65, 0.1 + v * 0.07), j: 0.2}); if (v > 3) SES.hit('wood2', 60, {v: 0.14, j: 0.3}); },
  feather() { SES.hit('air', 60, {v: 0.35}); [0, 1, 2, 3].forEach((i) => SES.hit('kalimba', SES.deg(i, 1), {v: 0.26, t: i * 0.05, rv: 0.4})); },
  win() { SES.duck(1.3, 0.22); SES.sig('whistle', {v: 0.34, o: 12, gap: .12}); [0, 1.6, 3, 4, 4.6].forEach((k) => SES.hit('palm', 60, {v: .45, t: k * .12, rv: .3})); SES.hit('stomp', 60, {v: .5, t: .48}); SES.hit('crash', 60, {v: 0.2, t: 0.36}); SES.hit('clap', 60, {v: 0.4, t: 0.36, rv: 0.3}); [0, 2, 3].forEach((d) => SES.hit('marimba', SES.deg(d), {v: 0.3, t: 0.48})); },
  fail() { SES.duck(1.1, 0.25); SES.sig('whistle', {v: 0.3, o: 12, gap: 0.16, flip: 1}); SES.hit('thud', 60, {v: 0.3, t: 0.5}); },
  meow() { SES.hit(aniVoice('cat'), 60, {v: 0.34, j: 0.16}); }, bark() { SES.hit(aniVoice('dog'), 60, {v: 0.36, j: 0.14}); },
  hey() { SES.hit(Math.random() < 0.5 ? 'hey' : 'hey2', 60, {v: 0.34, j: 0.2}); }, yay() { SES.hit('yay', 60, {v: 0.34, rate: 1.25, j: 0.14}); },
  flap() { for (let k = 0; k < 5; k++) SES.hit('air', 60, {v: 0.2 + 0.06 * (k % 2), rate: 2.6 + k * 0.15, t: k * 0.07}); },
  tap() { SES.hit('wood', 60, {v: 0.2}); SES.hit('kalimba', SES.deg(0, 1), {v: 0.12}); },
  buy() { SES.hit('coin', 60, {v: 0.35}); SES.sig('kalimba', {v: 0.3, o: 12, gap: 0.08, t: 0.08}); },
  no() { SES.hit('wood2', 60, {v: 0.3}); SES.hit('wood2', 60, {v: 0.26, t: 0.1, rate: 0.8}); },
};
