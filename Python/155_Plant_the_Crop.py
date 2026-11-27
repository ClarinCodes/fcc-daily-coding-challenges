# 12-01-2026 | 27-11-2026

# Find how many plants of given crop type can fit in your field.
# area_of_field and size_of_corp is given.

def get_number_of_plants(field_size, unit, crop):

    area_of_field = {
            # unit : area in sq meters
            "acres" : 4046.86,
            "hectares" : 10000
            }

    size_of_corp = {
            # corp : Space per plan
            "corn" : 1,
            "wheat" : 0.1,
            "soybeans" : 0.5,
            "tomatoes" : 0.25,
            "lettuce" : 0.2
            }

    return int(field_size * area_of_field[unit] / size_of_corp[crop])
