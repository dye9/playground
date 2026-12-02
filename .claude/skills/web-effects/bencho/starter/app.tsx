import { useEffect, useLayoutEffect, useRef, useState, type ReactNode } from "react";
import { createRoot } from "react-dom/client";
import "./tokens.css";
import "./bench.css";
import { Like } from "./like/Like";
import "./like/Like.css";
import { Counter } from "./rolling-counter/Counter";
import "./rolling-counter/Counter.css";
import { SlideConfirm } from "./slide-confirm/SlideConfirm";
import "./slide-confirm/SlideConfirm.css";
import { MagneticSelect } from "./magnet-select/MagneticSelect";
import "./magnet-select/MagneticSelect.css";
import { Slingshot } from "./slingshot/Slingshot";
import "./slingshot/Slingshot.css";
import { ToastStack } from "./toast-stack/ToastStack";
import "./toast-stack/ToastStack.css";
import { Particles } from "./particles/Particles";
import "./particles/Particles.css";
import { play, type SoundName } from "./sounds/sounds";

/* Some blocks have a fixed drawing size (Particles 480x400, Slingshot 360 wide). On a phone, scale them
   down to fit the card. Both blocks map the pointer through getBoundingClientRect, so they stay accurate. */
function Fit({ children }: { children: ReactNode }) {
  const outer = useRef<HTMLDivElement>(null), inner = useRef<HTMLDivElement>(null);
  const [fit, setFit] = useState({ s: 1, h: 0, x: 0 });
  useLayoutEffect(() => {
    const o = outer.current!, i = inner.current!;
    const measure = () => {
      const nw = i.offsetWidth, nh = i.offsetHeight;
      const avail = (o.parentElement?.clientWidth ?? nw) - 24;
      const s = Math.min(1, avail / nw);
      const x = Math.max(0, (o.clientWidth - nw * s) / 2);   /* center by hand: overflowing grid items start-align */
      setFit(f => (Math.abs(f.s - s) < 0.001 && Math.abs(f.x - x) < 0.5 && f.h === nh * s ? f : { s, h: nh * s, x }));
    };
    measure();
    const ro = new ResizeObserver(measure); ro.observe(o.parentElement!);
    return () => ro.disconnect();
  }, []);
  return (
    <div ref={outer} className="fit" style={{ height: fit.h || undefined }}>
      <div ref={inner} className="fit-in" style={{ transform: `translateX(${fit.x}px) scale(${fit.s})` }}>{children}</div>
    </div>
  );
}

type Hooks = Partial<Record<"onPointerDown" | "onPointerUp" | "onPointerEnter", SoundName>>;

/* Sounds are attached from the outside: the blocks stay untouched, which is the point of the test. */
function Card({ title, use, sound, hooks, on, wide, children }: {
  title: string; use: string; sound: string; hooks: Hooks; on: boolean; wide?: boolean; children: ReactNode;
}) {
  const fire = (n?: SoundName) => { if (on && n) play(n); };
  return (
    <section className={"card" + (wide ? " wide" : "")}>
      <div className="stage bench-card-stage"
        onPointerDown={() => fire(hooks.onPointerDown)}
        onPointerUp={() => fire(hooks.onPointerUp)}
        onPointerEnter={() => fire(hooks.onPointerEnter)}>
        {children}
      </div>
      <div className="meta">
        <h2>{title}</h2>
        <p>{use}</p>
        <p className="snd">Sound: {sound}</p>
      </div>
    </section>
  );
}

/* The slide block marks itself with data-done when it finishes; listen for that to play "paid". */
function SlideWithSound({ on }: { on: boolean }) {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const el = ref.current; if (!el) return;
    const mo = new MutationObserver(() => {
      if (on && el.querySelector("[data-done]")) play("paid");
    });
    mo.observe(el, { attributes: true, attributeFilter: ["data-done"], subtree: true });
    return () => mo.disconnect();
  }, [on]);
  return <div ref={ref}><SlideConfirm /></div>;
}

function App() {
  const [on, setOn] = useState(false);
  return (
    <main>
      <header>
        <p className="eyebrow">Interaction bench</p>
        <h1>Bencho, on trial</h1>
        <p className="lede">Seven free blocks and their sounds, dropped in unchanged. Press, drag, throw. Turn sound on first; phones only start audio after a tap.</p>
        <button type="button" className="snd-btn" aria-pressed={on} onClick={() => { const n = !on; setOn(n); if (n) play("glint"); }}>
          {on ? "Sound on" : "Sound off"}
        </button>
      </header>

      <div className="grid">
        <Card on={on} title="Like" use="Reward moments: saving a project, favoriting a level." sound="plop" hooks={{ onPointerDown: "plop" }}>
          <Like />
        </Card>
        <Card on={on} title="Rolling counter" use="Scores, prices, XP. Tap, hold, or drag and fling." sound="dial" hooks={{ onPointerDown: "dial" }}>
          <Counter />
        </Card>
        <Card on={on} title="Slide to confirm" use="Deliberate actions: start the run, send the order." sound="paid on completion" hooks={{}}>
          <SlideWithSound on={on} />
        </Card>
        <Card on={on} title="Magnetic select" use="Character, mode or plan pickers." sound="glint" hooks={{ onPointerDown: "glint" }}>
          <MagneticSelect />
        </Card>
        <Card on={on} title="Slingshot" use="A tiny game loop: pull, release, watch it bounce." sound="toss on release" hooks={{ onPointerUp: "toss" }}>
          <Fit><Slingshot /></Fit>
        </Card>
        <Card on={on} title="Toast stack" use="Notifications that stay out of the way until you reach for them." sound="whisk" hooks={{ onPointerEnter: "whisk" }}>
          <ToastStack />
        </Card>
        <Card on={on} wide title="Particles" use="Hero backgrounds that react to a pointer. Press for a shockwave and a new shape." sound="wisp" hooks={{ onPointerDown: "wisp" }}>
          <Fit><Particles /></Fit>
        </Card>
      </div>

      <footer>Blocks and sounds: Bencho by Lorenzo Cabra, MIT license. Bundled with React and Framer Motion.</footer>
    </main>
  );
}

createRoot(document.getElementById("root")!).render(<App />);
