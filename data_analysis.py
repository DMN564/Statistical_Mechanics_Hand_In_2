
import numpy as np
import matplotlib.pyplot as plt
import uncertainties as un

H = np.array([
    -0.30,-0.28,-0.26,-0.24,-0.22,
    -0.20,-0.18,-0.16,-0.14,-0.12,
    -0.10,-0.08,-0.06,-0.04,-0.02,
     0.00, 0.02, 0.04, 0.06, 0.08,
     0.10, 0.12, 0.14, 0.16, 0.18,
     0.20, 0.22, 0.24, 0.26, 0.28, 0.30
])

m_up = np.array([
    un.ufloat(-0.9921,0.0014), un.ufloat(-0.9919,0.0014),

    un.ufloat(-0.9916,0.0014), un.ufloat(-0.9913,0.0015),

    un.ufloat(-0.9911,0.0015), un.ufloat(-0.9907,0.0016),

    un.ufloat(-0.9903,0.0016), un.ufloat(-0.9899,0.0016),

    un.ufloat(-0.9897,0.0017), un.ufloat(-0.9893,0.0017),

    un.ufloat(-0.9888,0.0017), un.ufloat(-0.9885,0.0018),

    un.ufloat(-0.9880,0.0018), un.ufloat(-0.9875,0.0019),
    un.ufloat(-0.9870,0.0019), un.ufloat(-0.9865,0.0020),
    un.ufloat(0.9870,0.0020), un.ufloat(0.9875,0.0019),
    un.ufloat(0.9879,0.0018), un.ufloat(0.9884,0.0017),
    un.ufloat(0.9888,0.0017), un.ufloat(0.9892,0.0018),
    un.ufloat(0.9895,0.0017), un.ufloat(0.9900,0.0016),
    un.ufloat(0.9903,0.0016), un.ufloat(0.9906,0.0016),
    un.ufloat(0.9910,0.0016), un.ufloat(0.9913,0.0015),
    un.ufloat(0.9916,0.0015), un.ufloat(0.9919,0.0014),
    un.ufloat(0.9921,0.0014)
])

m_up_neg_val = np.array([x.nominal_value for x in m_up])
m_up_neg_err = np.array([x.std_dev for x in m_up])

fig, ax = plt.subplots()

ax.errorbar(
    H, m_up_neg_val,
    yerr=m_up_neg_err,
    fmt='o',
    markersize=7,
    color='#1f77b4',
    markeredgecolor='black',
    ecolor='gray',
    elinewidth=1.5,
    capsize=4,
    alpha=0.9,
    zorder=3
)

ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

ax.set_xticks([-0.3,-0.2,-0.1,0.0,0.1,0.2,0.3])
ax.set_yticks([-1.0,-0.75,-0.5,-0.25,0.25,0.5,0.75,1.0])

ax.set_title(r'Full m-H Phase Diagram for $s_i=1$')
ax.set_xlabel("H", loc='right')
ax.set_ylabel(r"$\left<m\right>$", loc='top')
ax.grid(True)

plt.show()

mask_neg = H <= 0

fig, ax = plt.subplots()

ax.errorbar(
    H[mask_neg], m_up_neg_val[mask_neg],
    yerr=m_up_neg_err[mask_neg],
    fmt='o',
    markersize=7,
    color='#1f77b4',
    markeredgecolor='black',
    ecolor='gray',
    elinewidth=1.5,
    capsize=4,
    alpha=0.9,
    zorder=3
)

ax.spines['left'].set_position('zero')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

ax.set_xlim(-0.31, 0)
ax.set_ylim(-0.994, -0.985)

ax.set_title(r'm-H Phase Diagram for $s_i=1$ and $H < 0$')
ax.set_xlabel("H", loc='left')
ax.set_ylabel(r"$\left<m\right>$", loc='top')
ax.grid(True)

plt.show()

mask_pos = H > 0

fig, ax = plt.subplots()

ax.errorbar(
    H[mask_pos], m_up_neg_val[mask_pos],
    yerr=m_up_neg_err[mask_pos],
    fmt='o',
    markersize=7,
    color='#1f77b4',
    markeredgecolor='black',
    ecolor='gray',
    elinewidth=1.5,
    capsize=4,
    alpha=0.9,
    zorder=3
)

plt.gca().spines['left'].set_position('zero')
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.xlim(0, 0.31)
plt.ylim(0.985, 0.994)
plt.title(r'm-H Phase Diagram for $s_i=1$ and $H > 0$')
plt.xlabel("H",loc='right')
plt.ylabel(r"$\left<m\right>$", loc='top')
plt.grid(True)
plt.show()

m_down = np.array([un.ufloat(-0.9921,0.0014),un.ufloat(-0.9918,0.0015),
                   un.ufloat(-0.9916,0.0015),un.ufloat(-0.9913,0.0015),
                   un.ufloat(-0.9910,0.0015),un.ufloat(-0.9906,0.0016),
                   un.ufloat(-0.9903,0.0016),un.ufloat(-0.9900,0.0016),
                   un.ufloat(-0.9896,0.0017),un.ufloat(-0.9894,0.0017),
                   un.ufloat(-0.9889,0.0018),un.ufloat(-0.9885,0.0018),
                   un.ufloat(-0.9881,0.0019),un.ufloat(-0.9875,0.0020),
                   un.ufloat(-0.9870,0.0021), un.ufloat(-0.9865,0.0021),

                   un.ufloat(0.9870,0.0019),un.ufloat(0.9876,0.0019),
                   un.ufloat(0.9879,0.0018),un.ufloat(0.9884,0.0018),
                   un.ufloat(0.9889,0.0017),un.ufloat(0.9893,0.0015),
                   un.ufloat(0.9896,0.0015),un.ufloat(0.9899,0.0016),
                   un.ufloat(0.9903,0.0016),un.ufloat(0.9904,0.0015),
                   un.ufloat(0.9910,0.0015),un.ufloat(0.9913,0.0014),
                   un.ufloat(0.9917,0.0015),un.ufloat(0.9918,0.0014),
                   un.ufloat(0.9920,0.0014)])

m_down_neg_val = np.array([x.nominal_value for x in m_down])
m_down_neg_err = np.array([x.std_dev for x in m_down])

fig, ax = plt.subplots()

ax.errorbar(
    H, m_down_neg_val,
    yerr=m_down_neg_err,
    fmt='o',
    markersize=7,
    color='#1f77b4',
    markeredgecolor='black',
    ecolor='gray',
    elinewidth=1.5,
    capsize=4,
    alpha=0.9,
    zorder=3
)

ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

ax.set_xticks([-0.3,-0.2,-0.1,0.0,0.1,0.2,0.3])
ax.set_yticks([-1.0,-0.75,-0.5,-0.25,0.25,0.5,0.75,1.0])

ax.set_title(r'Full m-H Phase Diagram for $s_i=-1$')
ax.set_xlabel("H", loc='right')
ax.set_ylabel(r"$\left<m\right>$", loc='top')
ax.grid(True)

plt.show()

mask_neg = H <= 0

fig, ax = plt.subplots()

ax.errorbar(
    H[mask_neg], m_down_neg_val[mask_neg],
    yerr=m_down_neg_err[mask_neg],
    fmt='o',
    markersize=7,
    color='#1f77b4',
    markeredgecolor='black',
    ecolor='gray',
    elinewidth=1.5,
    capsize=4,
    alpha=0.9,
    zorder=3
)

ax.spines['left'].set_position('zero')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

ax.set_xlim(-0.31, 0)
ax.set_ylim(-0.994, -0.980)

ax.set_title(r'm-H Phase Diagram for $s_i=-1$ and $H < 0$')
ax.set_xlabel("H", loc='left')
ax.set_ylabel(r"$\left<m\right>$", loc='top')
ax.grid(True)

plt.show()

mask_pos = H > 0

fig, ax = plt.subplots()

ax.errorbar(
    H[mask_pos], m_down_neg_val[mask_pos],
    yerr=m_down_neg_err[mask_pos],
    fmt='o',
    markersize=7,
    color='#1f77b4',
    markeredgecolor='black',
    ecolor='gray',
    elinewidth=1.5,
    capsize=4,
    alpha=0.9,
    zorder=3
)

plt.gca().spines['left'].set_position('zero')
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.xlim(0, 0.31)
plt.ylim(0.985, 0.994)
plt.title(r'm-H Phase Diagram for $s_i=-1$ and $H > 0$')
plt.xlabel("H",loc='right')
plt.ylabel(r"$\left<m\right>$", loc='top')
plt.grid(True)
plt.show()

###Part 2####
m_values = [-0.990,-0.988,-0.986,-0.984,-0.982,
            -0.980,-0.978,-0.976,-0.974,-0.972,
            -0.970,-0.968,-0.966,-0.964,-0.962,
            -0.960,-0.958,-0.956,-0.954,-0.952,-0.950]

energy_values = np.array([un.ufloat(-1.9627,0.0011),un.ufloat(-1.9560,0.0014),
                          un.ufloat(-1.9494,0.0016),un.ufloat(-1.9432,0.0019),
                          un.ufloat(-1.9378,0.0027),un.ufloat(-1.9314,0.0028),
                          un.ufloat(-1.9264,0.0033),un.ufloat(-1.9229,0.0044),
                          un.ufloat(-1.9181,0.0046),un.ufloat(-1.9178,0.0067),
                          un.ufloat(-1.9108,0.0053),un.ufloat(-1.9261,0.0051),
                          un.ufloat(-1.9289,0.0085),un.ufloat(-1.9318,0.0069),
                          un.ufloat(-1.9294,0.0070),un.ufloat(-1.9290,0.0054),
                          un.ufloat(-1.9300,0.0075),un.ufloat(-1.9277,0.0061),
                          un.ufloat(-1.9271,0.0091),un.ufloat(-1.9288,0.0073),
                          un.ufloat(-1.9286,0.0084)])
rho_values = np.array([(1 + m)/2 for m in m_values])
e_val = [x.nominal_value for x in energy_values]
e_val_err = [x.std_dev for x in energy_values]

plt.errorbar(
    rho_values, e_val,
    yerr=e_val_err,
    fmt='o',
    markersize=7,
    color='#1f77b4',
    markeredgecolor='black',
    ecolor='gray',
    elinewidth=1.5,
    capsize=4,
    alpha=0.9,
    zorder=3
)
dilute = [(8*rho - 2) for rho in rho_values]
plt.plot(rho_values,dilute,label=r"$E/V\approx -2 + 8\rho$")
plt.ylim(-1.97, -1.90)
plt.xlabel(r"$\rho$")
plt.ylabel(r"$\left<E\right>$")
plt.grid(True)
plt.legend()
plt.show()

energy_values_circle=\
    [un.ufloat(-1.9662,0.0010),un.ufloat(-1.9558,0.0013),
     un.ufloat(-1.9500,0.0016),un.ufloat(-1.9427,0.0020),
     un.ufloat(-1.9377,0.0023),un.ufloat(-1.9330,0.0025),
     un.ufloat(-1.9271,0.0032),un.ufloat(-1.9219,0.0041),
     un.ufloat(-1.9163,0.0059),un.ufloat(-1.9207,0.0067),
     un.ufloat(-1.9192,0.0086),un.ufloat(-1.9198,0.0105),
     un.ufloat(-1.9288,0.0072),un.ufloat(-1.9278,0.0066),
     un.ufloat(-1.9291,0.0066),un.ufloat(-1.9266,0.0081),
     un.ufloat(-1.9289,0.0066),un.ufloat(-1.9293,0.0061),
     un.ufloat(-1.9287,0.0080),un.ufloat(-1.9278,0.0065),
     un.ufloat(-1.9282,0.0064)]

e_circle = [x.nominal_value for x in energy_values_circle]
e_circle_err = [x.std_dev for x in energy_values_circle]

plt.errorbar(
    rho_values, e_circle,
    yerr=e_circle_err,
    fmt='o',
    markersize=7,
    color='#1f77b4',
    markeredgecolor='black',
    ecolor='gray',
    elinewidth=1.5,
    capsize=4,
    alpha=0.9,
    zorder=3
)
plt.plot(rho_values,dilute,label=r"$E/V\approx -2 + 8\rho$")
plt.xlabel(r"$\rho$")
plt.ylabel(r"$\left<E\right>$")
plt.ylim(-1.97, -1.90)
plt.grid(True)
plt.legend()
plt.show()