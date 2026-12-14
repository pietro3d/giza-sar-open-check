// Stesso fit di replica/fuoco_native.cpp (cos e sin di kz*z senza intercetta, SST centrata per
// componente, n=2W, p=4), ma restituisce il punteggio e il rapporto b/a di OGNI finestra invece del
// solo massimo. punteggio[j*nwin+s] = R2 aggiustato della finestra che parte da s alla quota j
// (-1 se la finestra non e' valutabile), ba[...] = rapporto fra i semiassi dell'ellisse del fit.
#include <algorithm>
#include <cmath>
#include <cstddef>
#include <vector>

extern "C" void fuoco_finestre(const double* q, const double* kz, const double* z,
                                std::size_t k, std::size_t nz, std::size_t w,
                                float* punteggio, float* ba) {
    const std::size_t nwin = k - w + 1;
    const double penalita = (2.0 * w - 1.0) / (2.0 * w - 5.0);
    std::vector<double> x(k), y(k);
    std::vector<double> sx(k + 1, 0), sy(k + 1, 0), ec(k + 1, 0), en(k + 1, 0);
    const double base_x = q[0], base_y = q[1];
    for (std::size_t i = 0; i < k; ++i) {
        x[i] = q[2 * i]; y[i] = q[2 * i + 1];
        const double dx = x[i] - base_x, dy = y[i] - base_y;
        sx[i + 1] = sx[i] + dx; sy[i + 1] = sy[i] + dy;
        ec[i + 1] = ec[i] + dx * dx + dy * dy;
        en[i + 1] = en[i] + x[i] * x[i] + y[i] * y[i];
    }
    std::vector<double> cc(k + 1), ss(k + 1), cs(k + 1), cx(k + 1), sxx(k + 1), cy(k + 1), syy(k + 1);
    for (std::size_t j = 0; j < nz; ++j) {
        cc[0] = ss[0] = cs[0] = cx[0] = sxx[0] = cy[0] = syy[0] = 0;
        for (std::size_t i = 0; i < k; ++i) {
            const double fase = kz[i] * z[j];
            const double c = std::cos(fase), s = std::sin(fase);
            cc[i + 1] = cc[i] + c * c; ss[i + 1] = ss[i] + s * s; cs[i + 1] = cs[i] + c * s;
            cx[i + 1] = cx[i] + c * x[i]; sxx[i + 1] = sxx[i] + s * x[i];
            cy[i + 1] = cy[i] + c * y[i]; syy[i + 1] = syy[i] + s * y[i];
        }
        for (std::size_t s0 = 0; s0 < nwin; ++s0) {
            const std::size_t f = s0 + w;
            float& out_p = punteggio[j * nwin + s0];
            float& out_b = ba[j * nwin + s0];
            out_p = -1.0f; out_b = 0.0f;
            const double dx = sx[f] - sx[s0], dy = sy[f] - sy[s0];
            const double sst = ec[f] - ec[s0] - (dx * dx + dy * dy) / static_cast<double>(w);
            const double energia = en[f] - en[s0];
            if (!(sst > 0.0 && energia > 0.0)) continue;
            const double a = cc[f] - cc[s0], b = ss[f] - ss[s0], c = cs[f] - cs[s0];
            const double diagonale = a * b, det = diagonale - c * c;
            if (!(det > 1e-9 * diagonale)) continue;
            const double pcx = cx[f] - cx[s0], psx = sxx[f] - sxx[s0];
            const double pcy = cy[f] - cy[s0], psy = syy[f] - syy[s0];
            const double inv = 1.0 / det;
            const double bx_c = (b * pcx - c * psx) * inv, bx_s = (a * psx - c * pcx) * inv;
            const double by_c = (b * pcy - c * psy) * inv, by_s = (a * psy - c * pcy) * inv;
            const double spiegata = bx_c * pcx + bx_s * psx + by_c * pcy + by_s * psy;
            const double sse = std::max(0.0, energia - spiegata);
            out_p = static_cast<float>(1.0 - (sse / sst) * penalita);
            const double norma = bx_c * bx_c + bx_s * bx_s + by_c * by_c + by_s * by_s;
            const double area = std::abs(bx_c * by_s - bx_s * by_c);
            // area/norma = r/(1+r^2) con r = b/a in [0,1]  ->  r = (1 - sqrt(1-4m^2)) / (2m)
            const double m = norma > 0 ? std::min(0.5, area / norma) : 0.0;
            out_b = static_cast<float>(m > 0 ? (1.0 - std::sqrt(std::max(0.0, 1.0 - 4.0 * m * m))) / (2.0 * m) : 0.0);
        }
    }
}
