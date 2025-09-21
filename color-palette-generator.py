from math import atan

# my best
grayscale_dict = {
	0.941,
	0.8481,
	0.7543,
	0.6415,
	0.5104,
	0.3194,
	0.184,
	0.1085,
	0.066,
	0.0365,
	0.0191,
	0.0122
}

# bell curve
grayscale_dict = {
	0.9905,
	0.9704,
	0.9456,
	0.9153,
	0.8784,
	0.8340,
	0.7806,
	0.7168,
	0.6409,
	0.5509,
	0.4491,
	0.3591,
	0.2832,
	0.2194,
	0.1660,
	0.1216,
	0.0847,
	0.0544,
	0.0296,
	0.0095
}
def signum(x):
	if x > 0:
		return 1
	elif x < 0:
		return -1
	else:
		return 0

# def srgb_luminance(r, g, b):
# 	sr = scolor_luminance(r / 255)
# 	sg = scolor_luminance(g / 255)
# 	sb = scolor_luminance(b / 255)
# 	# print(f"sRGB:\tR:{sr} G:{sg} B:{sb}")
# 	return 0.2126 * sr + 0.7152 * sg + 0.0722 * sb

# def scolor_luminance(color):
# 	# if sRGB <= 0.04045 then RGB = sRGB/12.92 else RGB = ((sRGB+0.055)/1.055) ^ 2.4
# 	if color <= 0.04045:
# 		scolor = color / 12.92
# 	else:
# 		scolor = ((color + 0.055) / 1.055) ** 2.4
# 	return scolor

def hex_to_rgb(hex_color):
	r = int(hex_color[0:2], 16)
	g = int(hex_color[2:4], 16)
	b = int(hex_color[4:6], 16)
	return r, g, b

def hex_to_hsl(r, g, b):
	# Find the maximum and minimum values
	max_val = max(r, g, b)
	min_val = min(r, g, b)
	
	# Calculate the lightness
	l = (max_val + min_val) / 2.0
	# Convert to percentage
	l *= 100
	
	# Calculate the saturation
	if max_val == min_val:
		s = 0.0  # Achromatic
	else:
		if l <= 0.5:
			s = (max_val - min_val) / (max_val + min_val)
		else:
			s = (max_val - min_val) / (2.0 - max_val - min_val)
	# Convert to percentage
	s *= 100

	# Calculate the hue
	delta_val = max_val - min_val

	if delta_val == 0:
		h = 0.0  # Achromatic
	else:
		if max_val == r:
			h = (g - b) / delta_val
			if g < b:
				h += 6.0
		elif max_val == g:
			h = 2.0 + (b - r) / delta_val
		elif max_val == b:
			h = 4.0 + (r - g) / delta_val

		h *= 60.0  # Convert to degrees

	return h, s, l

def hex_to_brightness(r, g, b):
	return (0.299 * r + 0.587 * g + 0.114 * b) / 255

def rgb_to_hex(r, g, b):
	r = color_to_hex(r)
	g = color_to_hex(g)
	b = color_to_hex(b)
	# r, g, b = rgb_corrector(r, g, b)
	# --- Define the colors and styles to use:
	# print(f'\thttps://www.colorhexa.com/{r}{g}{b}')
	return r, g, b

def color_to_hex(color):
	if color > 255:
		color = 255
	color = hex(color)[2:4]
	if len(color) == 1:
		return '0' + color
	else:
		return color

def hue_to_eyehue(h):
	# R = 126.18
	# G = 74.34
	# B = 159.48

	def graph(color):
		return 1 - color
	def normal(color):
		return (color / CDEV) * 360

	R = 0.299
	G = 0.587
	B = 0.114
	Y = (R + G) / 2
	C = (G + B) / 2
	M = (R + B) / 2

	R, G, B, Y, C, M = graph(R), graph(G), graph(B), graph(Y), graph(C), graph(M)
	CDEV = R + G + B + Y + C + M
	R, G, B, Y, C, M = normal(R), normal(G), normal(B), normal(Y), normal(C), normal(M)
	print(R, Y, G, C, B, M)

	YW = R # 63.09
	GN = YW + Y # 100.26
	CN = GN + G # 137.43
	BE = CN + C # 217.17
	MA = BE + B # 296.91

	def curveline(h):
		return 0.5 + atan(8 * (h - 0.5)) / 2.6516

	if h < 60:
		return curveline(h % 60 / 60) * (R / 2)
	elif h < 120:
		return YW + curveline(h % 60 / 60) * (Y / 2)
	elif h < 180:
		return GN + curveline(h % 60 / 60) * (G / 2)
	elif h < 240:
		return CN + curveline(h % 60 / 60) * (C / 2)
	elif h < 300:
		return BE + curveline(h % 60 / 60) * (B / 2)
	else:
		return MA + curveline(h % 60 / 60) * (M / 2)
	# if h < 30 or h > 330:
	# 	return curveline(h % 60 / 60) * (R / 2)
	# elif h < 90:
	# 	return YW + curveline(h % 60 / 60) * (Y / 2)
	# elif h < 150:
	# 	return GN + curveline(h % 60 / 60) * (G / 2)
	# elif h < 210:
	# 	return CN + curveline(h % 60 / 60) * (C / 2)
	# elif h < 270:
	# 	return BE + curveline(h % 60 / 60) * (B / 2)
	# elif h < 330:
	# 	return MA + curveline(h % 60 / 60) * (M / 2)

def colors_palette(r, g, b, h):
	M = max(r, g, b)
	m = min(r, g, b)
	delta = M - m
	mid = h % 60 / 60
	delta = int(mid * delta)

	if h < 60:
		return M, m + delta, m
	elif h < 120:
		return M - delta, M, m
	elif h < 180:
		return m, M, m + delta
	elif h < 240:
		return m, M - delta, M
	elif h < 300:
		return m + delta, m, M
	else:
		return M, m, M - delta

def rgbcmy_generator(r, g, b, hue):
	print()
	# lums = '93.88,87.19,75.61,61.14,42.57,28.39,18.04,11.21,6.51,3.47,2.08'
	# lums = '69.0,44.0,19.0,7.0'
	# lums = '71.53,44.7,22.31,7.55,2.78'
	lums = '71.53,44.7,22.31,7.55,2.78'
	# color_schemes = ((330, 0, 30), (0, 90, 180, 270))
	color_schemes = (240, 330, 0, 30, 120, 180)
	# color_schemes = (270, 330, 0, 30, 90, 180)
	# for scheme in range(len(color_schemes)):
	palettes = ''
	filters = ''
	names = ''
	labels = ''
	for value in color_schemes:
		# print("Old: ", r, g, b)
		pr, pg, pb = colors_palette(r, g, b, (hue + value) % 360)
		# hex = color_to_hex(pr) + color_to_hex(g) + color_to_hex(b)
		# print(f"Color\t{pr, pg, pb}\t (#{color_to_hex(pr) + color_to_hex(pg) + color_to_hex(pb)})")
		pr, pg, pb = rgb_to_hex(pr, pg, pb)
		palettes += f'%23{pr}{pg}{pb},'
		filters += '0%7C0,'
		names += f'{int((hue + value) % 360)}'
		if value == 0:
			names += '-main,'
		elif value == 180:
			names += '-complementary,'
		elif value == 30 or value == 330:
			names += '-analogous,'
		elif value == 90 or value == 270:
			names += '-tetradic,'
		elif value == 120 or value == 240:
			names += '-triadic,'
		else:
			names += '-unusual,'

		#nr, ng, nb = rgb_normalizer(r, g, b)
		#for value in grayscale_dict:
		#	h, l, s = colorsys.rgb_to_hls(nr, ng, nb)
		#	l = value / 12
		#	nr, ng, nb = colorsys.hls_to_rgb(h, l, s)
		#	rgb_to_hex(int(255 * nr), int(255 * ng), int(255 * nb))
	palettes = palettes[:-1]
	filters = filters[:-1]
	names = names[:-1]
	labels = names
	href = f'https://grayscale.design/app?lums={lums}&palettes={palettes}&filters={filters}&names={names}&labels={labels}'
	print(href)


		# print("New:\t", cr, cg, cb)
		# M = max(cr, cg, cb)
		# m = min(cr, cg, cb)
		# # lightness = (M + m) / 2

		# cbr = hex_to_brightness(cr, cg, cb)
		# # print(f"cbr: {cbr} \th: {h}")
		# cbr /= br

		# for value in grayscale_dict:
		# 	h, l, s = colorsys.rgb_to_hls(nr, ng, nb)
		# 	l = value
		# 	nr, ng, nb = colorsys.hls_to_rgb(h, l, s)
		# 	rgb_to_hex(int(255 * nr), int(255 * ng), int(255 * nb))
			# rgb_to_hex(int(value * r), int(value * g), int(value * b))

		# #r, g, b = int(r / cbr), int(g / cbr), int(b / cbr)
		# for i in range(-3, 4):
		# 	# i = 1 + 2 * signum(i) / 100 * (abs(i) + 2) ** 2
		# 	# i = (1 + i / 50) ** abs(i)
		# 	# i = 1 + (i / 10)
		# 	if i < 0:
		# 		i = cbr * (0.8 ** abs(i))
		# 	elif i > 0:
		# 		i = 1 - cbr * (0.8 ** abs(i))
		# 	else:
		# 		i = cbr
		# 	print(i, end=' ')
		# 	rgb_to_hex(int(i * cr / cbr), int(i * cg / cbr), int(i * cb / cbr))
		# # gray = hex_to_brightness(r, g, b)
		# # print(f"Gray: {gray}")
		# hue += 360 / values
		# if hue >= 360:
		# 	hue -= 360

# def rgb_corrector(r, g, b):
# 	rgb = [[r, 'r'], [g, 'g'], [b, 'b']]
# 	rgb.sort(reverse = True)
# 	for i in range(3):
# 		if rgb[i][0] >= 255:
# 			rgb[i][0] = 255
# 			if rgb[i][1] == 'r':
# 				rem = rgb[i][0] * (1 - 0.299)
# 			elif rgb[i][1] == 'g':
# 				rem = rgb[i][0] * (1 - 0.587)
# 			elif rgb[i][1] == 'b':
# 				rem = rgb[i][0] * (1 - 0.114)
# 			for j in range(i + 1, 3):
# 				if rgb[j][1] == 'r':
# 					rgb[j][0] += int(rem * 0.299 / 3)
# 				elif rgb[j][1] == 'g':
# 					rgb[j][0] += int(rem * 0.587 / 3)
# 				elif rgb[j][1] == 'b':
# 					rgb[j][0] += int(rem * 0.114 / 3)
# 				if rgb[j][0] > 255:
# 					rgb[j][0] = 255
# 	rgb = sorted(rgb, key = lambda x: x[1], reverse = True)
# 	return color_to_hex(rgb[0][0]), color_to_hex(rgb[1][0]), color_to_hex(rgb[2][0])

def hex_to_base8(hex_color):
	# Remove the '#' if present and convert to uppercase
	hex_color = hex_color.lstrip('#').upper()
	
	# Validate the hex color
	if len(hex_color) != 6 or not all(c in '0123456789ABCDEF' for c in hex_color):
		raise ValueError("Invalid hex color format. Expected #RRGGBB or RRGGBB.")

	r, g, b = hex_to_rgb(hex_color)
	h, s, l = hex_to_hsl(r / 255, g / 255, b / 255)
	print(f" RGB:\tR:{r} G:{g} B:{b}")
	print(f" HSL:\tH:{round(h, 1)} S:{round(s, 1)} L:{round(l, 1)}")
	# print(f"RGBmax:\t{color_maximizer(r, g, b)}")

	# rl = 0.2126 * R + 0.7152 * G + 0.0722 * B
	# rl = srgb_luminance(r, g, b)
	# print(f" RL:\t{rl}")

	# br = 0.299 * R + 0.587 * G + 0.114 * B
	br = hex_to_brightness(r, g, b)
	print(f" Br:\t{br}")

	# hue = hex_to_hue(r, g, b)
	# print(f" Hue:\t{hue}")

	rgbcmy_generator(r, g, b, h)

	# for fg in range(30, 38):
	# 	for bg in range(40, 48):
	# 			code = f"1;{fg};{bg}"
	# 			print(f"\033[{code}m {code} \033[0m", end=" ")
	# 	print()  # Newline after each row
	# print()  # Extra newline between normal and bold

# Приклад використання
hex_to_base8("#76a144")
# hex_to_base8("#6272a4")
# hex_to_base8("#282a36")
# hex_to_base8("#000000") # Hue: 0
# hex_to_base8("#ff0000") # Hue: 0		Color: "Red"
# hex_to_base8("#ffff00") # Hue: 60		Color: "Yellow"
# hex_to_base8("#00ff00") # Hue: 120	Color: "Green"
# hex_to_base8("#00ffff") # Hue: 180	Color: "Cyan"
# hex_to_base8("#0000ff") # Hue: 240	Color: "Blue"
# hex_to_base8("#ff00ff") # Hue: 300	Color: "Magenta"
# hex_to_base8("#ffffff") # Hue: 0
