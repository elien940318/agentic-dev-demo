package kr.elice.shop.inventory.application;

import java.util.List;
import kr.elice.shop.catalog.application.CatalogService;
import kr.elice.shop.inventory.domain.Reservation;
import kr.elice.shop.inventory.domain.ReservationRepository;
import kr.elice.shop.shared.DomainException;
import kr.elice.shop.shared.ErrorCode;
import org.springframework.stereotype.Service;

/** 재고 예약 컨텍스트 애플리케이션 서비스입니다. */
@Service
public class InventoryService {

    private final CatalogService catalog;
    private final ReservationRepository reservations;

    public InventoryService(CatalogService catalog, ReservationRepository reservations) {
        this.catalog = catalog;
        this.reservations = reservations;
    }

    /** 가용 재고를 계산합니다. 물리 재고에서 활성 예약 합계를 뺍니다. */
    public int available(String productId) {
        int physical = catalog.get(productId).stockQuantity();
        int reserved = reservations.findActiveByProduct(productId)
                .stream().mapToInt(Reservation::qty).sum();
        return physical - reserved;
    }

    /**
     * 수량을 예약합니다. 동시성을 위해 productId 로 인터닝된 락을 사용합니다.
     * oversell 방지: 가용분 초과 예약은 INSUFFICIENT_STOCK 으로 거부합니다.
     */
    public Reservation reserve(String productId, int qty) {
        synchronized (productId.intern()) {
            if (available(productId) < qty) {
                throw new DomainException(ErrorCode.INSUFFICIENT_STOCK,
                        "가용 재고가 부족합니다. 가용: " + available(productId) + ", 요청: " + qty);
            }
            Reservation r = new Reservation(reservations.nextId(), productId, qty);
            return reservations.save(r);
        }
    }

    /** 예약을 확정합니다. 물리 재고를 실제로 차감합니다. */
    public void confirm(String reservationId) {
        Reservation r = reservations.findById(reservationId)
                .orElseThrow(() -> new DomainException(ErrorCode.NOT_FOUND,
                        "예약을 찾을 수 없습니다: " + reservationId));
        r.confirm();
        reservations.save(r);
        catalog.reduceStock(r.productId(), r.qty());
    }

    /** 예약을 해제합니다. 이미 해제된 예약은 멱등하게 통과합니다. */
    public void release(String reservationId) {
        reservations.findById(reservationId).ifPresent(r -> {
            boolean wasConfirmed = r.release();
            reservations.save(r);
            if (wasConfirmed) {
                catalog.addStock(r.productId(), r.qty());
            }
        });
    }

    public void releaseAll(List<String> reservationIds) {
        reservationIds.forEach(this::release);
    }
}
