package kr.elice.shop.shared;

import java.util.List;

/** 페이지 조회 결과를 표현하는 공용 값 객체입니다. */
public record Page<T>(List<T> items, long total, int page, int size, int pages) {

    public static <T> Page<T> of(List<T> all, int page, int size) {
        int safePage = Math.max(1, page);
        int safeSize = Math.max(1, size);
        long total = all.size();
        int pages = (int) ((total + safeSize - 1) / safeSize);
        int from = Math.min((safePage - 1) * safeSize, all.size());
        int to = Math.min(from + safeSize, all.size());
        return new Page<>(all.subList(from, to), total, safePage, safeSize, pages);
    }
}
