// Only the model route, for an OpenClaw that keeps the ChatGPT sign-in and does nothing else (machine/openclaw_lean.py). The
// whole plugin beside it has the same route; OpenClaw loads one of the two.
import { registerModelRoute } from './model-route.ts';

export default {
  id: 'the-machine-route',
  name: 'The Machine model route',
  description: "Makes The Machine's own model calls on the sign-in OpenClaw keeps",
  register(api: any) { registerModelRoute(api); },
};
