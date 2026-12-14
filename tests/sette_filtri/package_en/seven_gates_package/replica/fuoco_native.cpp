#include <algorithm>
#include <cmath>
#include <cstddef>
#include <vector>

namespace {

struct Momenti {
    double x = 0;
    double y = 0;
    double energia_centrata = 0;
    double energia = 0;
    std::size_t mancanti = 0;
};

struct Finestra {
    std::size_t fine;
    double sst;
    double energia;
};

struct Proiezioni {
    double cc = 0;
    double ss = 0;
    double cs = 0;
    double cx = 0;
    double sx = 0;
    double cy = 0;
    double sy = 0;
};

}  // namespace

extern "C" void fuoco_vettoriale(const double* q, const double* kz, const double* z,
                                  std::size_t k, std::size_t nz, std::size_t w,
                                  double* risultato) {
    const double penalita = (2.0 * w - 1.0) / (2.0 * w - 5.0);
    std::vector<Momenti> momenti(k + 1);
    std::vector<double> x(k), y(k), onda(k);
    double base_x = 0, base_y = 0;
    for (std::size_t i = 0; i < k; ++i) {
        if (std::isfinite(q[2 * i]) && std::isfinite(q[2 * i + 1])) {
            base_x = q[2 * i];
            base_y = q[2 * i + 1];
            break;
        }
    }
    for (std::size_t i = 0; i < k; ++i) {
        auto& m = momenti[i + 1];
        m = momenti[i];
        if (!std::isfinite(q[2 * i]) || !std::isfinite(q[2 * i + 1]) ||
            !std::isfinite(kz[i])) {
            ++m.mancanti;
            continue;
        }
        x[i] = q[2 * i];
        y[i] = q[2 * i + 1];
        onda[i] = kz[i];
        const double dx = x[i] - base_x;
        const double dy = y[i] - base_y;
        m.x += dx;
        m.y += dy;
        m.energia_centrata += dx * dx + dy * dy;
        m.energia += x[i] * x[i] + y[i] * y[i];
    }

    std::vector<Finestra> finestre;
    finestre.reserve(k - w + 1);
    for (std::size_t fine = w; fine <= k; ++fine) {
        const auto& a = momenti[fine - w];
        const auto& b = momenti[fine];
        const double dx = b.x - a.x;
        const double dy = b.y - a.y;
        const double sst = b.energia_centrata - a.energia_centrata -
                           (dx * dx + dy * dy) / static_cast<double>(w);
        const double energia = b.energia - a.energia;
        if (a.mancanti == b.mancanti && sst > 0.0 && energia > 0.0) {
            finestre.push_back({fine, sst, energia});
        }
    }
    if (finestre.empty()) {
        return;
    }

    // |det(B)| / ||B||² = (b/a) / (1 + (b/a)²), monotona per 0 ≤ b/a ≤ 1.
    constexpr double soglia_ellisse = 0.1 / (1.0 + 0.1 * 0.1);
    std::vector<Proiezioni> cumulata(k + 1);
    for (std::size_t j = 0; j < nz; ++j) {
        Proiezioni p;
        for (std::size_t i = 0; i < k; ++i) {
            const double fase = onda[i] * z[j];
            const double c = std::cos(fase), s = std::sin(fase);
            p.cc += c * c;
            p.ss += s * s;
            p.cs += c * s;
            p.cx += c * x[i];
            p.sx += s * x[i];
            p.cy += c * y[i];
            p.sy += s * y[i];
            cumulata[i + 1] = p;
        }
        double massimo = 0.0;
        for (const auto& f : finestre) {
            const auto& a = cumulata[f.fine - w];
            const auto& b = cumulata[f.fine];
            const double cc = b.cc - a.cc, ss = b.ss - a.ss, cs = b.cs - a.cs;
            const double diagonale = cc * ss;
            const double det = diagonale - cs * cs;
            if (!(det > 1e-9 * diagonale)) {
                continue;
            }
            const double cx = b.cx - a.cx, sx = b.sx - a.sx;
            const double cy = b.cy - a.cy, sy = b.sy - a.sy;
            const double inv = 1.0 / det;
            const double bx_c = (ss * cx - cs * sx) * inv;
            const double bx_s = (cc * sx - cs * cx) * inv;
            const double by_c = (ss * cy - cs * sy) * inv;
            const double by_s = (cc * sy - cs * cy) * inv;
            const double spiegata = bx_c * cx + bx_s * sx + by_c * cy + by_s * sy;
            const double sse = std::max(0.0, f.energia - spiegata);
            const double score = 1.0 - (sse / f.sst) * penalita;
            if (!(score > massimo)) {
                continue;
            }
            const double norma = bx_c * bx_c + bx_s * bx_s + by_c * by_c + by_s * by_s;
            const double area = std::abs(bx_c * by_s - bx_s * by_c);
            if (area > soglia_ellisse * norma) {
                massimo = score;
            }
        }
        risultato[j] = massimo;
    }
}
