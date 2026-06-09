package kr.elice.shop.inventory.infrastructure;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.stream.Collectors;
import kr.elice.shop.inventory.domain.Reservation;
import kr.elice.shop.inventory.domain.ReservationRepository;
import kr.elice.shop.inventory.domain.ReservationStatus;
import org.springframework.stereotype.Repository;

/** 인메모리 예약 저장소입니다. 외부 DB 없이 테스트·데모에서 사용됩니다. */
@Repository
public class InMemoryReservationRepository implements ReservationRepository {

    private final Map<String, Reservation> store = new LinkedHashMap<>();
    private final AtomicInteger seq = new AtomicInteger(1);

    @Override
    public Reservation save(Reservation reservation) {
        store.put(reservation.id(), reservation);
        return reservation;
    }

    @Override
    public Optional<Reservation> findById(String id) {
        return Optional.ofNullable(store.get(id));
    }

    @Override
    public List<Reservation> findActiveByProduct(String productId) {
        return store.values().stream()
                .filter(r -> r.productId().equals(productId)
                        && r.status() == ReservationStatus.RESERVED)
                .collect(Collectors.toList());
    }

    @Override
    public String nextId() {
        return "resv_" + seq.getAndIncrement();
    }
}
