// Invisibility pixel shader for a TouchDesigner GLSL TOP.
// Original implementation (not decayingsun's .tox) - same idea: person mask + clean plate.
//
// GLSL TOP inputs (wire in this order):
//   0  live video / Movie File In      (the shot with you in it)
//   1  clean plate                     (Cache TOP holding one frame with nobody in it)
//   2  hide mask, white = invisible    (NVIDIA Background TOP on Windows,
//                                      AppleVisionMask on Mac, or a matte from cloak.py --save-mask)
//   3  blurred mask                    (input 2 -> Blur TOP, size ~40) for rainbow stripes / refraction
//
// Uniforms (GLSL TOP > Vectors page; "Uniform Name" exactly as below):
//   uTime      absTime.seconds
//   uFill      0 = clean plate, 1 = borrow pixels from beside you (no plate needed)
//   uOffset    0.12   side offset for uFill = 1 (UV units)
//   uCRT       0.6    CRT glitch inside the invisible area (0 = off)
//   uRefract   0.004  background wobble inside you (0 = perfectly invisible)
//   uRainbow   0      0..1 rainbow/zebra stripe ghost
//   uDensity   60     stripe count
//   uSpeed     4      stripe speed

uniform float uTime;
uniform float uFill;
uniform float uOffset;
uniform float uCRT;
uniform float uRefract;
uniform float uRainbow;
uniform float uDensity;
uniform float uSpeed;

out vec4 fragColor;

float mask(vec2 uv) { return texture(sTD2DInputs[2], uv).r; }
float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }

vec3 rainbow(float h) {
    h = fract(h);
    return clamp(vec3(abs(h * 6.0 - 3.0) - 1.0, 2.0 - abs(h * 6.0 - 2.0),
                      2.0 - abs(h * 6.0 - 4.0)), 0.0, 1.0);
}

vec3 bgAt(vec2 uv) {
    if (uFill < 0.5) return texture(sTD2DInputs[1], uv).rgb;
    for (int k = 1; k <= 6; k++)
        for (int s = 0; s < 2; s++) {
            vec2 p = uv + vec2((s == 0 ? 1.0 : -1.0) * uOffset * float(k), 0.0);
            if (p.x > 0.0 && p.x < 1.0 && mask(p) < 0.02) return texture(sTD2DInputs[0], p).rgb;
        }
    return texture(sTD2DInputs[1], uv).rgb;
}

void main() {
    vec2 uv = vUV.st;
    vec2 res = uTDOutputInfo.res.zw;
    vec3 src = texture(sTD2DInputs[0], uv).rgb;
    float d = texture(sTD2DInputs[3], uv).r;
    float m = mask(uv);
    // CRT spills a little past the outline
    float spill = max(m, d * uCRT * 0.6);
    if (spill < 0.002) { fragColor = TDOutputSwizzle(vec4(src, 1.0)); return; }

    float phase = (d * 1.6 + (1.0 - uv.y) * 0.35 + 0.05 * sin(uv.x * 40.0 + uTime * 1.3))
                  * uDensity - uTime * uSpeed;
    vec2 p = uv + uRefract * vec2(sin(phase), cos(phase * 0.7));

    vec3 ghost;
    if (uCRT > 0.0) {
        float y = uv.y * res.y;
        float jit = sin(y * 0.21 + uTime * 23.0) * sin(y * 0.037 - uTime * 7.0) * 3.0 * uCRT;
        float tearRow = floor(uTime * 8.0);
        if (abs(uv.y - hash(vec2(tearRow, 1.0))) < 0.02 && hash(vec2(tearRow, 2.0)) < 0.3 * uCRT)
            jit += (hash(vec2(tearRow, 3.0)) - 0.5) * 50.0 * uCRT;
        vec2 o = vec2(jit / res.x, 0.0);
        vec2 split = vec2(4.0 * uCRT / res.x, 0.0);
        ghost = vec3(bgAt(p + o - split).r, bgAt(p + o).g, bgAt(p + o + split).b);
        float scan = 1.0 - 0.45 * uCRT * (0.5 + 0.5 * cos(y * 6.2831 / 3.0));
        float band = exp(-pow((1.0 - uv.y - mod(uTime * 0.35, 1.3) + 0.15) * 7.0, 2.0)) * 0.16 * uCRT;
        ghost = ghost * scan + band + (hash(uv * res + uTime) - 0.5) * 0.1 * uCRT;
        ghost.g += 0.025 * uCRT;
    } else {
        ghost = bgAt(p);
    }

    if (uRainbow > 0.0) {
        float stripe = clamp(sin(phase) * 1.25 + 0.5, 0.0, 1.0);
        vec3 col = rainbow(phase / 6.2831 * 0.12 + uTime * 0.05) * (0.35 + 0.65 * stripe) + ghost * 0.25;
        float luma = dot(ghost, vec3(0.299, 0.587, 0.114));
        col = mix(col, vec3(stripe * 0.85 + luma * 0.15), smoothstep(0.55, 0.05, uv.y) * 0.8);
        ghost = mix(ghost, col, uRainbow);
    }

    fragColor = TDOutputSwizzle(vec4(mix(src, ghost, spill), 1.0));
}
