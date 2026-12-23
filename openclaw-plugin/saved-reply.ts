// A to-do's run ends at its save. The result (or blocker) is in and the to-do shows it, so OpenClaw skips the model step
// that would only say so (canDeliverSourceReply, docs/plugins/tool-plugins.md, "Deliver the reply directly"; OpenClaw
// 2026.11.33 on, with assistant_signals called directly, not through Tool Search or Code Mode; elsewhere the run ends its
// turn itself, as before). A how-to the service did not keep goes back to the run: it may give it again.
const LANDED = ['prepared', 'completed', 'snoozed', 'held'];

export function savedReply(action: string, answer: any): {details?: {ok: true, sourceReply: {text: string}}} {
  const landed = action === 'prepare' ? LANDED.includes(answer?.status) && !String(answer.procedure || '').startsWith('not kept')
    : action === 'preparation_blocked' && !!answer?.status;
  return landed ? {details: {ok: true, sourceReply: {text: 'Saved.'}}} : {};
}
