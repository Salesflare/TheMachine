import assert from 'node:assert/strict';
import {backgroundFallbacks} from '../openclaw-plugin/background-model.ts';

const primary = 'openai/gpt-6.2-sol';
const safe = 'other-key/claude-sonnet-4-6';
const config = {agents:{defaults:{model:{primary,fallbacks:['work-key/gpt-6.3-astra',safe,'openai/gpt-10.12-astra']}}}};
const context = {modelProviderId:'openai',modelId:'gpt-6.2-sol'};
const job = 'abcd'.repeat(8);
const route = (key, extras={}) => backgroundFallbacks(config, {...context, sessionKey:key, ...extras});
for (const label of ['signals','profile','routine','skills']) {
  assert.deepEqual(route('agent:main:assistant-review-'+label+'-'+job), {fallbacksOverride:[safe]});
}
assert.equal(route('agent:main:main'), undefined);
assert.equal(route('agent:main:assistant-review-preparation-'+job), undefined);
assert.deepEqual(route('agent:main:assistant-review-preparation-'+job,
  {inputProvenance:{kind:'internal_system',sourceTool:'machine-background'}}), {fallbacksOverride:[safe]});
assert.deepEqual(route('agent:main:explicit:model-run-799fa247-68a7-4bce-8d83-1cb499e12149'), {fallbacksOverride:[safe]});
assert.deepEqual(route('agent:main:assistant-review-signals-'+job,
  {modelProviderId:'other-key',modelId:'claude-sonnet-4-6'}), {fallbacksOverride:[]});

const astra = 'openai/gpt-6-astra';
const astraConfig = {agents:{defaults:{models:{[astra]:{}},model:{primary:astra,fallbacks:[astra,safe]}}}};
const review = {sessionKey:'agent:main:assistant-review-signals-'+job, modelProviderId:'openai'};
assert.deepEqual(backgroundFallbacks(astraConfig, {...review, modelId:'gpt-6-astra'}), {fallbacksOverride:[safe]});
assert.deepEqual(backgroundFallbacks(astraConfig, {...review, modelId:'gpt-6.10-sol'}), {fallbacksOverride:[]});
