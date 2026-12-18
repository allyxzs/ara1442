"""Redshift core: z, recession velocity, approximate distance/lookback."""
import math
C_KM_S=299792.458
MPC_KM=3.0856775814913673e19
YEAR_S=365.25*86400
def analyze(observed_nm,rest_nm,h0=70.0):
    if observed_nm<=0 or rest_nm<=0: raise ValueError("wavelengths must be positive")
    if not (20<=h0<=150): raise ValueError("h0 out of range 20..150")
    z=observed_nm/rest_nm-1.0
    if z<=-0.99: raise ValueError("redshift too negative")
    beta=((1+z)**2-1)/((1+z)**2+1) if z>0 else z  # relativistic Doppler (intuition)
    hubble_mpc=C_KM_S/h0
    # Flat H0-only approximations, documented as teaching estimates.
    distance=hubble_mpc*math.log1p(z) if z>0 else hubble_mpc*z
    hubble_time_gyr=(MPC_KM/h0)/YEAR_S/1e9
    lookback=hubble_time_gyr*(z/(1+z)) if z>0 else hubble_time_gyr*z
    return {"redshift_z":round(z,6),"velocity_km_s":round(beta*C_KM_S,1),
      "beta":round(beta,6),"distance_mpc":round(distance,2),
      "lookback_gyr":round(lookback,3),"scale_factor":round(1/(1+z),6)}
def demo():
    return analyze(984.42,656.28,70.0)  # H-alpha shifted to z=0.5, fixed fictional galaxy
def grafico_svg():
    pts=[]
    for i in range(61):
        z=i/20.0; d=analyze(656.28*(1+z),656.28,70.0)
        x=70+z/3*760; y=430-min(360,d["lookback_gyr"]/12*360)
        pts.append("%.1f,%.1f"%(x,y))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="500" viewBox="0 0 900 500">'
      '<rect width="900" height="500" fill="#070b14"/>'
      '<text x="70" y="45" font-family="sans-serif" font-size="26" font-weight="bold" fill="#eef2ff">Lookback time vs redshift (approx.)</text>'
      '<line x1="70" y1="430" x2="830" y2="430" stroke="#5a698c" stroke-width="2"/>'
      '<polyline fill="none" stroke="#ef4444" stroke-width="4" points="'+" ".join(pts)+'"/>'
      '<text x="70" y="470" font-family="sans-serif" font-size="16" fill="#aab6d3">z 0 → 3 · ARA 1442 · flat H0-only approximation</text></svg>\n')
