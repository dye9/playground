// Emoji mosaic core. Shared, byte for byte, by the web page and the TouchDesigner GLSL TOP
// (build.py pastes it into both). The host defines:
//   uRes (output size in px), srcAt(uv, lod), atlasAt(uv, grad)
//   float uniforms: uCell, uScale, uThresh, uJitter, uRandom, uSizeVar, uSeed,
//                   uCount, uGrid, uInvert, uReach, uSrcTexel, uAtlasPremult
// Idea: cut the frame into a grid; every cell whose brightness clears the threshold draws
// one emoji sprite, picked from an atlas sorted dark -> bright, so bright parts of the
// subject get bright emojis (skulls, ghosts, clouds) and mid-tones get yellows.
// Sprites can be bigger than their cell (uScale > 1), so neighbours overlap like the reel.

float hash12(vec2 p) {                      // Dave Hoskins' hash: stable on every GPU
  vec3 p3 = fract(vec3(p.xyx) * 0.1031);
  p3 += dot(p3, p3.yzx + 33.33);
  return fract((p3.x + p3.y) * p3.z);
}

vec4 emojiMosaic(vec2 px) {
  vec4 acc = vec4(0.0);                     // premultiplied colour of the stack so far
  vec2 c0 = floor(px / uCell);
  float lod = log2(max(uCell * uSrcTexel, 1.0));  // read the source averaged over one cell
  int reach = int(uReach);
  for (int j = reach; j >= -reach; j--) {   // top rows first, so lower sprites land on top
    for (int i = -reach; i <= reach; i++) {
      vec2 c = c0 + vec2(float(i), float(j));
      vec2 s = c + uSeed * vec2(13.0, 7.0);
      float r1 = hash12(s), r2 = hash12(s + 31.7), r3 = hash12(s + 77.3), r4 = hash12(s + 151.9);
      vec2 ctr = (c + 0.5 + (vec2(r1, r2) - 0.5) * uJitter) * uCell;
      vec3 col = srcAt(ctr / uRes, lod).rgb;
      float l = dot(col, vec3(0.2126, 0.7152, 0.0722));
      if (uInvert > 0.5) l = 1.0 - l;
      if (l < uThresh) continue;
      float t = clamp((l - uThresh) / max(1.0 - uThresh, 0.001), 0.0, 1.0);
      float size = uCell * uScale * mix(1.0, 0.55 + 0.9 * r3, uSizeVar);
      vec2 q = (px - ctr) / size + 0.5;
      if (q.x < 0.0 || q.y < 0.0 || q.x > 1.0 || q.y > 1.0) continue;
      float rank = clamp(mix(0.12, 1.0, pow(t, 0.6)) + (r4 - 0.5) * uRandom, 0.0, 1.0);  // skip the near-black emojis
      float idx = floor(rank * (uCount - 1.0) + 0.5);
      vec2 tile = vec2(mod(idx, uGrid), floor(idx / uGrid));
      vec2 auv = vec2((tile.x + q.x) / uGrid, 1.0 - (tile.y + 1.0 - q.y) / uGrid);
      vec4 e = atlasAt(auv, 1.0 / (size * uGrid));  // uv step per pixel: clean mipmaps
      if (uAtlasPremult < 0.5) e.rgb *= e.a;
      acc = e + acc * (1.0 - e.a);          // "over": this sprite on top of the stack
    }
  }
  return acc;
}
