import json 
import orbit_calculation_class as orbit


def main_elliptical():
    with open('Orbital_project_python/case_analysis/elliptical_study_v1.json', 'r') as f:
        data = json.load(f)

    for item in data:
        miu = orbit.calculate_miu(item['m1'], item['m2'])
        elliptical_orbit = orbit.EllipticalOrbit(
            eccentricity=item['eccentricity'],
            miu=miu,
            semi_major_axis=item['semi_major_axis']
        )

        elliptical_orbit.r_calculation(item['time'])
        print(elliptical_orbit)

def main_hyperbolic():
    with open('Orbital_project_python/case_analysis/hyperbolic_study_v1.json', 'r') as f:
        data = json.load(f)

    for item in data:
        miu = orbit.calculate_miu(item['m1'], item['m2'])
        hyperbolic_orbit = orbit.HyperbolicOrbit(
            eccentricity=item['eccentricity'],
            miu=miu,
            rp=item['rp'],
            vp=item['vp']
        )

        hyperbolic_orbit.r_calculation(item['time'])
        print(hyperbolic_orbit)

""" main_elliptical()  """
main_hyperbolic()