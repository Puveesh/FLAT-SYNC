package com.flatmate.repository;

import com.flatmate.model.GroupPropertyVote;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface GroupPropertyVoteRepository extends JpaRepository<GroupPropertyVote, Long> {
}
