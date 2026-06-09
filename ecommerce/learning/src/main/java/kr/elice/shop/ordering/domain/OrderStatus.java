package kr.elice.shop.ordering.domain;

/**
 * 주문 상태입니다.
 *
 * <p>정방향: CREATED → PAID → FULFILLED. CREATED·PAID 에서만 취소(CANCELLED)가
 * 가능합니다. FULFILLED·CANCELLED 는 terminal 상태입니다.</p>
 */
public enum OrderStatus {
    CREATED,
    PAID,
    FULFILLED,
    CANCELLED
}
