// Single-pass cinematic post-processing: depth of field, zoom / whip motion blur for transitions,
// speed lines, flash, colour grade, vignette, light grain. Tone mapping + sRGB output.
import * as THREE from 'three';

export class Post {
  constructor(renderer, W, H, samples = 4) {
    this.r = renderer; this.W = W; this.H = H;
    const depth = new THREE.DepthTexture(W, H); depth.type = THREE.UnsignedIntType;
    this.rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples, depthTexture: depth, depthBuffer: true });
    this.scene = new THREE.Scene();
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.mat = new THREE.ShaderMaterial({
      uniforms: {
        tCol: { value: this.rt.texture }, tDepth: { value: depth },
        res: { value: new THREE.Vector2(W, H) }, near: { value: 0.1 }, far: { value: 1000 },
        focus: { value: 10 }, dof: { value: 0 }, zoomBlur: { value: 0 }, whip: { value: 0 }, speed: { value: 0 }, flash: { value: 0 },
        time: { value: 0 }, sat: { value: 1.12 }, contrast: { value: 1.06 }, warm: { value: 0.0 }, vignette: { value: 0.32 }, grain: { value: 0.018 },
        tint: { value: new THREE.Color('#ffffff') }, fade: { value: 0 },
      },
      vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
      fragmentShader: `
        uniform sampler2D tCol; uniform sampler2D tDepth; uniform vec2 res; uniform float near, far, focus, dof, zoomBlur, whip, speed, flash, time, sat, contrast, warm, vignette, grain, fade; uniform vec3 tint;
        varying vec2 vUv;
        float lin(float d){ float z = d * 2.0 - 1.0; return (2.0 * near * far) / (far + near - z * (far - near)); }
        float hash(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
        vec3 sampleDof(vec2 uv){
          vec3 c = texture2D(tCol, uv).rgb;
          if (dof <= 0.001) return c;
          float d = lin(texture2D(tDepth, uv).r);
          float coc = clamp(abs(d - focus) / max(d, 0.001) * dof, 0.0, 1.0);
          if (d < focus) coc *= 0.55; // foreground blurs less (avoids halos on the subject)
          if (coc < 0.02) return c;
          vec3 acc = c; float wsum = 1.0;
          float rad = coc * 14.0;
          for (int i = 0; i < 14; i++) {
            float a = float(i) * 2.39996; float r = sqrt(float(i) + 0.5) / sqrt(14.0);
            vec2 o = vec2(cos(a), sin(a)) * r * rad / res;
            float ds = lin(texture2D(tDepth, uv + o).r);
            float w = ds < focus * 0.92 && d > focus ? 0.15 : 1.0; // don't bleed the sharp subject into the background
            acc += texture2D(tCol, uv + o).rgb * w; wsum += w;
          }
          return acc / wsum;
        }
        void main(){
          vec2 uv = vUv; vec3 col;
          if (zoomBlur > 0.001 || whip > 0.001) {
            vec3 acc = vec3(0.0); vec2 dir = (uv - 0.5);
            for (int i = 0; i < 12; i++) {
              float k = float(i) / 11.0;
              vec2 o = -dir * zoomBlur * 0.22 * k + vec2(whip * 0.12 * (k - 0.5), 0.0);
              acc += sampleDof(uv + o);
            }
            col = acc / 12.0;
          } else col = sampleDof(uv);
          // speed lines (radial streaks, strongest at the frame edges)
          if (speed > 0.001) {
            vec2 p = (uv - 0.5) * vec2(res.x / res.y, 1.0);
            float ang = atan(p.y, p.x); float rr = length(p);
            float lines = step(0.82, fract(sin(floor(ang * 90.0) * 91.7) * 43758.5)) * smoothstep(0.25, 0.75, rr);
            float flick = step(0.5, fract(sin(floor(ang * 90.0) * 13.1 + floor(time * 15.0)) * 9341.7));
            col = mix(col, vec3(1.0), lines * flick * speed * 0.55);
          }
          // grade (linear space, before tone mapping)
          col *= tint;
          float l = dot(col, vec3(0.2126, 0.7152, 0.0722));
          col = mix(vec3(l), col, sat);
          col = (col - 0.18) * contrast + 0.18; col = max(col, 0.0);
          col.r *= 1.0 + warm * 0.06; col.b *= 1.0 - warm * 0.06;
          vec2 v = uv - 0.5; col *= 1.0 - vignette * smoothstep(0.35, 0.95, length(v * vec2(1.0, 0.75)) * 1.25);
          col += (hash(uv * res + time) - 0.5) * grain;
          col = mix(col, vec3(4.0), flash);
          col = mix(col, vec3(0.0), fade);
          gl_FragColor = vec4(col, 1.0);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
        }`,
      depthTest: false, depthWrite: false,
    });
    this.mat.toneMapped = true;
    const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat); q.frustumCulled = false; this.scene.add(q);
    this.u = this.mat.uniforms;
  }
  render(scene, camera) {
    this.u.near.value = camera.near; this.u.far.value = camera.far;
    this.r.setRenderTarget(this.rt); this.r.render(scene, camera);
    this.r.setRenderTarget(null); this.r.render(this.scene, this.cam);
  }
}
