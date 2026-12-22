package com.flatmate.repository;

import com.flatmate.model.CoRenterGroup;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface GroupRepository extends JpaRepository<CoRenterGroup, Long> {
}
