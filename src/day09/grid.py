from itertools import combinations
from src.day09.point import Point

class Grid:
    # -----------------------------------------------------
    # Configuration
    # -----------------------------------------------------

    def __init__(self, points):
        self.min_x      = min(p.x for p in points)
        self.max_x      = max(p.x for p in points)
        self.min_y      = min(p.y for p in points)
        self.max_y      = max(p.y for p in points)
        self.points     = self._reorder_points(points)
        # self.points_map = self._build_points_map(self.points)


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def largest_red_area(self):
        pairs = combinations(self.points, 2)
        areas = [self._red_area(p0, p1) for p0, p1 in pairs]
        return max(areas)

    def largest_redgreen_area(self):
        points_map  = self._build_points_map(self.points)
        outside_ids = [p.id for p in points_map.values() if p.value == "O"]
        pairs       = combinations(self.points, 2)
        loop = 0
        max  = 0
        for c0, c1 in pairs:
            area = self._redgreen_area(outside_ids, c0, c1)
            if area > max:
                max = area
            loop += 1
            if loop % 1000 == 0:
                print(f"  Processed {loop} pairs; current max area: {max}")
        return max
        # areas       = [self._redgreen_area(outside_ids, c0, c1) for c0, c1 in pairs]
        # return max(areas)


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    # ========= AREA HELPERS ==============================

    def _red_area(self, c0, c1):
        return (abs(c0.x - c1.x) + 1) * (abs(c0.y - c1.y) + 1)

    def _redgreen_area(self, outside_ids, c0, c1):
        if self._is_rect_bounded(outside_ids, c0, c1):
            return self._red_area(c0, c1)
        return 0


    # ========= BOUND HELPERS =============================

    def _is_rect_bounded(self, outside_ids, c1, c2):
        if c1.x != c2.x and c1.y != c2.y:
            min_x = min(c1.x, c2.x)
            max_x = max(c1.x, c2.x)
            min_y = min(c1.y, c2.y)
            max_y = max(c1.y, c2.y)
            bounded = True
            for y, x in outside_ids:
                if (min_x <= x <= max_x) and (min_y <= y <= max_y):
                    bounded = False
                    break
            return bounded
        return True


    # ========= POINT HELPERS =============================

    def _add_edge(self, pmap, pdir, pout, c0, c1):
        if c0.x == c1.x:
            ndir  = "N" if c1.y < c0.y else "S"
            nout  = self._get_new_outside(pdir, pout, ndir)
            step  = -1  if ndir == "N"  else 1
            pmap  = self._mark_corner(pmap, pout, nout, c0)
            for y in range(c0.y + step, c1.y, step):
                p = Point(c0.x, y, "|")
                pmap = self._mark_edge(pmap, nout, p)
        else:
            ndir = "W" if c1.x < c0.x else "E"
            nout = self._get_new_outside(pdir, pout, ndir)
            step = -1  if ndir == "W"  else 1
            pmap = self._mark_corner(pmap, pout, nout, c0)
            for x in range(c0.x + step, c1.x, step):
                p = Point(x, c0.y, "-")
                pmap = self._mark_edge(pmap, nout, p)
        return pmap, ndir, nout, c1

    def _build_points_map(self, points):
        c0, cs = self._prep_points()
        pmap   = { c0.id: c0 }
        pdir   = "W"
        pout   = "S"
        for c1 in cs:
            pmap, pdir, pout, c0 = self._add_edge(pmap, pdir, pout, c0, c1)
        return pmap

    def _get_new_outside(self, pdir, pout, ndir):
        match (pdir, pout, ndir):
            case ("N", "E", "W") | ("N", "W", "E") | ("S", "E", "E") | ("S", "W", "W"):
                return "N"
            case ("N", "E", "E") | ("N", "W", "W") | ("S", "E", "W") | ("S", "W", "E"):
                return "S"
            case ("E", "N", "S") | ("E", "S", "N") | ("W", "N", "N") | ("W", "S", "S"):
                return "E"
            case ("E", "N", "N") | ("E", "S", "S") | ("W", "N", "S") | ("W", "S", "N"):
                return "W"
            case _:
                return "N"

    def _mark_corner(self, pmap, pout, nout, point):
        outs = [pout, nout]
        outs.sort()
        ids = []
        match outs:
            case ["E", "N"]:
                ids.append(point.east_id())
                ids.append(point.northeast_id())
                ids.append(point.north_id())
            case ["E", "S"]:
                ids.append(point.east_id())
                ids.append(point.southeast_id())
                ids.append(point.south_id())
            case ["N", "W"]:
                ids.append(point.west_id())
                ids.append(point.northwest_id())
                ids.append(point.north_id())
            case ["S", "W"]:
                ids.append(point.west_id())
                ids.append(point.southwest_id())
                ids.append(point.south_id())
        for id in ids:
            y, x = id
            p    = Point(x, y, "O")
            if p.id not in pmap:
                pmap[p.id] = p
        pmap[point.id] = point
        return pmap

    def _mark_edge(self, pmap, outside, point):
        ids = []
        match outside:
            case "N":
                if point.north_id() not in pmap:
                    ids.append(point.north_id())
            case "S":
                if point.south_id() not in pmap:
                    ids.append(point.south_id())
            case "E":
                if point.east_id() not in pmap:
                    ids.append(point.east_id())
            case "W":
                if point.west_id() not in pmap:
                    ids.append(point.west_id())
        for y, x in ids:
            p = Point(x, y, "O")
            pmap[p.id] = p
        pmap[point.id] = point
        return pmap

    def _prep_points(self):
        points = self.points.copy()
        c0      = points[0]
        cs      = points[1:] + [points[0]]
        return c0, cs

    def _reorder_points(self, points):
        left_edges  = [p for p in points if p.x == self.min_x]
        bottom_left = max(left_edges, key=lambda p: p.y)
        idx         = points.index(bottom_left)
        new_points  = points[idx:] + points[:idx]
        return new_points




    # def _is_bounded(self, p0):
    #     if p0.id in self.points:
    #         return True
    #     elif p0.id in self.vertices:
    #         return self.vertices[p0.id]
    #     else:
    #         count = 0
    #         x, y  = p0.x, p0.y
    #         while x < self.max_x + 2 and y < self.max_y + 2:
    #             x += 1
    #             y += 1
    #             if (y, x) in self.points:
    #                 count += 1
    #         # print(f"  Point {p0.id} crossed edges: {count}")
    #         self.vertices[p0.id] = True if count % 2 == 1 else False
    #         return self.vertices[p0.id]

    # def _check_unknown_point(self, point):
    #     x0      = point.x
    #     y0      = point.y
    #     mx      = self.max_x
    #     count   = 0
    #     on_edge = False
    #     for x1 in range(x0, mx + 2):
    #         p1 = Point(x1, y0, "?")
    #         if p1.id in self.points:
    #             v = self.points[p1.id].value
    #             if v in ["-", "|", "+"] and not on_edge:
    #                 count += 1
    #                 on_edge = True
    #         else:
    #             on_edge = False
    #     state = "I" if count % 2 == 1 else "O"
    #     return state



    # def _fill_from_point(self, point):
    #     print(f"Filling from point: {point.id}")
    #     points = set([point])
    #     while len(points) > 0:
    #         new_points = []
    #         for p in points:
    #             new_ids = [id for id in p.adjacent_ids() if id not in self.points]
    #             for id in new_ids:
    #                 y, x       = id
    #                 new_point  = Point(x, y, "I")
    #                 self.points[new_point.id] = new_point
    #                 new_points.append(new_point)
    #         points = set(new_points)



    # def _is_bounded(self, px, py, factor, limit):
    #     for x in range(px, limit + factor, factor):
    #         if (py, x) in self.pmap:
    #             return True
    #     return False

    # def _is_rectangle_bounded(self, p0, p1):
    #     # first vertex
    #     b1 = False
    #     v1 = Point(p1.x, p0.y, "O")
    #     if v1.id in self.pmap:
    #         b1 = True
    #     elif v1.id in self.vmap:
    #         b1 = self.vmap[v1.id]
    #     else:
    #         f1 = 1 if v1.x > p0.x else -1
    #         m1 = self.min_x if f1 == -1 else self.max_x
    #         b1 = self._is_bounded(v1.x, v1.y, f1, m1)
    #         self.vmap[v1.id] = b1
    #     # second vertex
    #     b2 = False
    #     v2 = Point(p0.x, p1.y, "O")
    #     if v2.id in self.pmap:
    #         b2 = True
    #     elif v2.id in self.vmap:
    #         b2 = self.vmap[v2.id]
    #     else:
    #         f2 = 1 if v2.x > p1.x else -1
    #         m2 = self.min_x if f2 == -1 else self.max_x
    #         b2 = self._is_bounded(v2.x, v2.y, f2, m2)
    #         self.vmap[v2.id] = b2
    #     # return evaluation
    #     return b1 and b2

    # def _redgreen_area(self, p0, p1):
    #     if self._is_rect_bounded(p0, p1):
    #         return self._red_area(p0, p1)
    #     return 0


    # ========= UTILITIES =================================

    def _print(self):
        for y in range(self.min_y - 1, self.max_y + 2):
            row = ""
            for x in range(self.min_x - 1, self.max_x + 2):
                if (y, x) in self.points_map:
                    row += self.points_map[(y, x)].value
                else:
                    row += "."
            print(row + "\n")