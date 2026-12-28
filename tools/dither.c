/* Atkinson dithering of an 8-bit greyscale PGM (P5) to 4 levels.
   Usage: dither in.pgm out.pgm   Output pixels are 0..3 (0 = ink, 3 = paper). */
#include <stdio.h>
#include <stdlib.h>
int main(int c, char **v) {
  if (c < 3) return 2;
  FILE *f = fopen(v[1], "rb"); int w, h, mx;
  if (!f || fscanf(f, "P5 %d %d %d", &w, &h, &mx) != 3) return 1; fgetc(f);
  unsigned char *in = malloc((size_t)w * h); if (fread(in, 1, (size_t)w * h, f) != (size_t)w * h) return 1; fclose(f);
  float *b = malloc(sizeof(float) * w * h);
  for (int i = 0; i < w * h; i++) b[i] = in[i] / 255.0f;
  /* luminance of the four palette greys, ink to paper */
  const float lv[4] = {0.0f, 0.36f, 0.66f, 1.0f};
  unsigned char *o = malloc((size_t)w * h);
  for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) {
    float p = b[y * w + x]; int k = 0; float best = 9;
    for (int j = 0; j < 4; j++) { float d = (p - lv[j]) * (p - lv[j]); if (d < best) { best = d; k = j; } }
    o[y * w + x] = (unsigned char)k; float e = (p - lv[k]) / 8.0f;
    int dx[6] = {1, 2, -1, 0, 1, 0}, dy[6] = {0, 0, 1, 1, 1, 2};
    for (int n = 0; n < 6; n++) { int X = x + dx[n], Y = y + dy[n];
      if (X >= 0 && X < w && Y < h) b[Y * w + X] += e; }
  }
  f = fopen(v[2], "wb"); fprintf(f, "P5\n%d %d\n3\n", w, h); fwrite(o, 1, (size_t)w * h, f); fclose(f);
  return 0;
}
