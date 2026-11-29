// Scene generator for the line-art skill.
// Renders a 3D scene with hidden-line removal (fogleman/ln) to a raw SVG.
//
//	go run . -preset city -out raw.svg
//	go run . -preset surface -frames 48 -out frames/f.svg   (orbit animation -> f_000.svg ...)
//	go run . -preset obj -obj model.obj -out raw.svg
//
// To make a custom scene, add a case to buildScene().
package main

import (
	"flag"
	"fmt"
	"log"
	"math"
	"math/rand"
	"os"
	"path/filepath"
	"strings"

	"github.com/fogleman/ln/ln"
)

var (
	preset = flag.String("preset", "city", "city | surface | spheres | cubes | obj")
	objIn  = flag.String("obj", "", "path to .obj or .stl (preset=obj)")
	out    = flag.String("out", "raw.svg", "output SVG path (with -frames, _NNN is appended)")
	w      = flag.Float64("w", 1600, "width in px")
	h      = flag.Float64("h", 1000, "height in px")
	fov    = flag.Float64("fov", 0, "vertical field of view in degrees (0 = preset default)")
	seed   = flag.Int64("seed", 1, "random seed (change for variations)")
	n      = flag.Int("n", 0, "density / count (0 = preset default)")
	frames = flag.Int("frames", 1, "number of frames; >1 orbits the camera 360 degrees")
	step   = flag.Float64("step", 0.01, "path chop step; smaller = more precise, slower")
)

type cam struct {
	eye, center, up ln.Vector
	fov             float64
}

func buildScene(rng *rand.Rand) (*ln.Scene, cam) {
	s := &ln.Scene{}
	up := ln.Vector{0, 0, 1}
	switch *preset {
	case "city": // skyscraper field
		k := pick(*n, 12)
		for x := -k; x <= k; x++ {
			for y := -k; y <= k; y++ {
				p := rng.Float64()*0.25 + 0.2
				z := rng.Float64()*3 + 1
				fx, fy := float64(x), float64(y)
				s.Add(ln.NewCube(ln.Vector{fx - p, fy - p, 0}, ln.Vector{fx + p, fy + p, z}))
			}
		}
		return s, cam{ln.Vector{1.75, 1.25, 6}, ln.Vector{0, 0, 0}, up, 90}
	case "surface": // math surface (wavy terrain)
		f := func(x, y float64) float64 { return 0.35 * math.Sin(x*1.6) * math.Cos(y*1.6) }
		box := ln.Box{Min: ln.Vector{-3, -3, -1}, Max: ln.Vector{3, 3, 1}}
		s.Add(gridFn{&ln.Function{Function: f, Box: box, Direction: ln.Below}})
		return s, cam{ln.Vector{5, 4, 3.2}, ln.Vector{0, 0, -0.4}, up, 40}
	case "spheres": // scattered spheres
		k := pick(*n, 40)
		for i := 0; i < k; i++ {
			c := ln.Vector{rng.Float64()*8 - 4, rng.Float64()*8 - 4, rng.Float64() * 2}
			s.Add(ln.NewSphere(c, rng.Float64()*0.6+0.3))
		}
		return s, cam{ln.Vector{10, 7.5, 6}, ln.Vector{0, 0, 0.3}, up, 42}
	case "cubes": // floating cube cluster
		k := pick(*n, 60)
		for i := 0; i < k; i++ {
			c := ln.Vector{rng.NormFloat64() * 1.5, rng.NormFloat64() * 1.5, rng.NormFloat64() * 1.5}
			r := rng.Float64()*0.35 + 0.15
			s.Add(ln.NewCube(c.SubScalar(r), c.AddScalar(r)))
		}
		return s, cam{ln.Vector{7, 5, 4}, ln.Vector{0, 0, 0}, up, 45}
	case "obj":
		if *objIn == "" {
			log.Fatal("-preset obj needs -obj path/to/model.obj|.stl")
		}
		var mesh *ln.Mesh
		var err error
		if strings.HasSuffix(strings.ToLower(*objIn), ".stl") {
			mesh, err = ln.LoadSTL(*objIn)
		} else {
			mesh, err = ln.LoadOBJ(*objIn)
		}
		if err != nil {
			log.Fatal(err)
		}
		mesh.UnitCube() // centered at origin, fits in a unit cube
		// OBJ/STL files are usually Y-up; rotate to ln's Z-up so the orbit works.
		s.Add(ln.NewTransformedShape(mesh, ln.Rotate(ln.Vector{1, 0, 0}, -math.Pi/2)))
		return s, cam{ln.Vector{-0.6, -2, 0.5}, ln.Vector{0, 0, 0}, up, 35}
	}
	log.Fatalf("unknown preset %q", *preset)
	return nil, cam{}
}

// gridFn draws a function surface as an x/y grid (ln's default Function.Paths
// is a spiral tuned to one specific demo).
type gridFn struct{ *ln.Function }

func (g gridFn) Paths() ln.Paths { return g.Function.Paths1() }

func pick(v, def int) int {
	if v > 0 {
		return v
	}
	return def
}

func main() {
	flag.Parse()
	rng := rand.New(rand.NewSource(*seed))
	scene, c := buildScene(rng)
	if *fov > 0 {
		c.fov = *fov
	}
	if dir := filepath.Dir(*out); dir != "." {
		os.MkdirAll(dir, 0o755)
	}
	// Orbit: rotate the eye around the vertical axis through center.
	off := c.eye.Sub(c.center)
	r := math.Hypot(off.X, off.Y)
	a0 := math.Atan2(off.Y, off.X)
	for i := 0; i < *frames; i++ {
		eye := c.eye
		path := *out
		if *frames > 1 {
			a := a0 + 2*math.Pi*float64(i)/float64(*frames)
			eye = ln.Vector{c.center.X + r*math.Cos(a), c.center.Y + r*math.Sin(a), c.eye.Z}
			ext := filepath.Ext(*out)
			path = fmt.Sprintf("%s_%03d%s", strings.TrimSuffix(*out, ext), i, ext)
		}
		paths := scene.Render(eye, c.center, c.up, *w, *h, c.fov, 0.1, 100, *step)
		if err := paths.WriteToSVG(path, *w, *h); err != nil {
			log.Fatal(err)
		}
		fmt.Fprintf(os.Stderr, "wrote %s (%d paths)\n", path, len(paths))
	}
}
